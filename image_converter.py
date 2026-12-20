import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image
from tkinterdnd2 import DND_FILES, TkinterDnD


class ImageConverterApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Python 圖片批次轉檔小工具 v2.0")
    self.root.geometry("520x480")
    self.root.resizable(False, False)

    # 存放待轉換的檔案路徑清單
    self.file_paths = []
    # 支援的輸入副檔名
    self.supported_exts = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff")

    self.create_widgets()

  def create_widgets(self):
    # 1. 拖曳上傳區 / 檔案清單
    frame_drop = ttk.LabelFrame(
        self.root, text="待轉檔清單（可直接拖曳圖片進來，或點擊下方按鈕）"
    )
    frame_drop.pack(fill=tk.BOTH, expand=True, padx=15, pady=10)

    # Listbox 加上捲軸
    scrollbar = ttk.Scrollbar(frame_drop)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    self.listbox = tk.Listbox(
        frame_drop,
        selectmode=tk.EXTENDED,
        yscrollcommand=scrollbar.set,
        font=("Consolas", 9),
    )
    self.listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
    scrollbar.config(command=self.listbox.yview)

    # 註冊拖曳功能到整個清單區域
    self.listbox.drop_target_register(DND_FILES)
    self.listbox.dnd_bind("<<Drop>>", self.on_drop)

    # 提示文字
    self.lbl_count = ttk.Label(self.root, text="目前已加入：0 個檔案")
    self.lbl_count.pack(pady=2)

    # 2. 檔案操作按鈕區
    frame_btns = ttk.Frame(self.root)
    frame_btns.pack(pady=5)

    ttk.Button(
        frame_btns, text="選擇圖片 (可複選)", command=self.select_files
    ).pack(side=tk.LEFT, padx=5)
    ttk.Button(
        frame_btns, text="選擇整個資料夾", command=self.select_folder
    ).pack(side=tk.LEFT, padx=5)
    ttk.Button(frame_btns, text="清空清單", command=self.clear_list).pack(
        side=tk.LEFT, padx=5
    )

    # 3. 輸出格式選擇區
    frame_format = ttk.Frame(self.root)
    frame_format.pack(pady=10)

    ttk.Label(frame_format, text="選擇輸出格式：").pack(side=tk.LEFT, padx=5)

    self.format_var = tk.StringVar(value="ICO")
    formats = ["ICO", "PNG", "JPG", "WEBP", "BMP"]
    self.combo_format = ttk.Combobox(
        frame_format,
        textvariable=self.format_var,
        values=formats,
        state="readonly",
        width=10,
    )
    self.combo_format.pack(side=tk.LEFT, padx=5)

    # 4. 進度條與執行按鈕
    self.progress = ttk.Progressbar(
        self.root, orient=tk.HORIZONTAL, length=400, mode="determinate"
    )
    self.progress.pack(pady=5)

    self.btn_convert = ttk.Button(
        self.root, text="開始批次轉檔", command=self.convert_images
    )
    self.btn_convert.pack(pady=10)

  def add_files(self, paths):
    """將合法且不重複的圖片路徑加入清單"""
    added = 0
    for path in paths:
      if os.path.isfile(path) and path.lower().endswith(self.supported_exts):
        if path not in self.file_paths:
          self.file_paths.append(path)
          self.listbox.insert(tk.END, os.path.basename(path))
          added += 1
      elif os.path.isdir(path):
        # 如果拖進來的是資料夾，自動掃描裡面所有支援的圖片
        folder_files = [
            os.path.join(path, f) for f in os.listdir(path)
        ]
        self.add_files(folder_files)

    self.lbl_count.config(text=f"目前已加入：{len(self.file_paths)} 個檔案")

  def on_drop(self, event):
    """處理拖曳放開事件"""
    # splitlist 能正確解析含有空白與大括號的路徑
    paths = self.root.tk.splitlist(event.data)
    self.add_files(paths)

  def select_files(self):
    """透過對話框複選多個檔案"""
    filetypes = [("圖片檔案", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff")]
    paths = filedialog.askopenfilenames(
        title="選擇圖片 (可按住 Ctrl/Shift 複選)", filetypes=filetypes
    )
    if paths:
      self.add_files(paths)

  def select_folder(self):
    """選擇整個資料夾"""
    folder = filedialog.askdirectory(title="選擇包含圖片的資料夾")
    if folder:
      self.add_files([folder])

  def clear_list(self):
    """清空待轉檔清單"""
    self.file_paths.clear()
    self.listbox.delete(0, tk.END)
    self.progress["value"] = 0
    self.lbl_count.config(text="目前已加入：0 個檔案")

  def convert_images(self):
    """執行批次轉檔"""
    if not self.file_paths:
      messagebox.showwarning("警告", "請先選擇或拖曳要轉換的圖片！")
      return

    output_dir = filedialog.askdirectory(title="選擇轉檔後的儲存資料夾")
    if not output_dir:
      return  # 使用者取消選擇

    target_format = self.format_var.get().upper()
    ext = f".{target_format.lower()}"

    total = len(self.file_paths)
    self.progress["maximum"] = total
    self.progress["value"] = 0

    success_count = 0
    failed_files = []

    for idx, file_path in enumerate(self.file_paths, start=1):
      try:
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        save_path = os.path.join(output_dir, f"{base_name}{ext}")

        with Image.open(file_path) as img:
          # 1. ICO 多尺寸支援
          if target_format == "ICO":
            sizes = [
                (256, 256),
                (128, 128),
                (64, 64),
                (48, 48),
                (32, 32),
                (16, 16),
            ]
            img.save(save_path, format="ICO", sizes=sizes)

          # 2. JPG 不支援透明通道
          elif target_format in ["JPG", "JPEG"]:
            if img.mode in ("RGBA", "P"):
              rgb_img = Image.new("RGB", img.size, (255, 255, 255))
              rgb_img.paste(
                  img,
                  mask=img.split()[3] if img.mode == "RGBA" else None,
              )
              rgb_img.save(save_path, format="JPEG", quality=95)
            else:
              img.convert("RGB").save(save_path, format="JPEG", quality=95)

          # 3. 一般格式轉換
          else:
            img.save(save_path, format=target_format)

        success_count += 1
      except Exception as e:
        failed_files.append(f"{os.path.basename(file_path)} ({str(e)})")

      # 更新進度條畫面
      self.progress["value"] = idx
      self.root.update_idletasks()

    # 顯示最終結果
    result_msg = f"轉檔完成！\n成功：{success_count} 張\n失敗：{len(failed_files)} 張"
    if failed_files:
      result_msg += "\n\n失敗清單：\n" + "\n".join(failed_files[:5])
      messagebox.showwarning("批次轉檔完成 (部分失敗)", result_msg)
    else:
      messagebox.showinfo("批次轉檔完成", result_msg)


if __name__ == "__main__":
  # 注意：這裡必須使用 TkinterDnD.Tk() 才能啟用拖曳功能
  root = TkinterDnD.Tk()
  app = ImageConverterApp(root)
  root.mainloop()
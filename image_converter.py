import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from PIL import Image


class ImageConverterApp:

  def __init__(self, root):
    self.root = root
    self.root.title("Python 圖片轉檔小工具")
    self.root.geometry("450x300")
    self.root.resizable(False, False)

    self.file_path = ""

    # UI 元件佈局
    self.create_widgets()

  def create_widgets(self):
    # 1. 檔案選擇區
    self.btn_select = ttk.Button(
        self.root, text="選擇原始圖片", command=self.select_file
    )
    self.btn_select.pack(pady=15)

    self.lbl_file = ttk.Label(
        self.root, text="尚未選擇任何檔案", wraplength=400
    )
    self.lbl_file.pack(pady=5)

    # 2. 輸出格式選擇區
    frame_format = ttk.Frame(self.root)
    frame_format.pack(pady=15)

    ttk.Label(frame_format, text="選擇輸出格式：").pack(
        side=tk.LEFT, padx=5
    )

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

    # 3. 執行轉檔按鈕
    self.btn_convert = ttk.Button(
        self.root, text="開始轉檔", command=self.convert_image
    )
    self.btn_convert.pack(pady=20)

  def select_file(self):
    # 選擇檔案對話框
    filetypes = [("圖片檔案", "*.png *.jpg *.jpeg *.webp *.bmp *.tiff")]
    path = filedialog.askopenfilename(title="選擇圖片", filetypes=filetypes)
    if path:
      self.file_path = path
      self.lbl_file.config(text=f"已選擇: {os.path.basename(path)}")

  def convert_image(self):
    if not self.file_path:
      messagebox.showwarning("警告", "請先選擇要轉換的圖片！")
      return

    target_format = self.format_var.get().upper()

    # 讓使用者選擇儲存路徑
    ext = f".{target_format.lower()}"
    save_path = filedialog.asksaveasfilename(
        defaultextension=ext,
        filetypes=[(f"{target_format} 檔案", f"*{ext}")],
        initialfile=f"output{ext}",
    )

    if not save_path:
      return  # 使用者取消儲存

    try:
      with Image.open(self.file_path) as img:
        # 特殊格式處理 1: ICO 多尺寸支援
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

        # 特殊格式處理 2: JPG 不支援 Alpha (透明) 通道
        elif target_format in ["JPG", "JPEG"]:
          if img.mode in ("RGBA", "P"):
            # 建立白色底圖將透明背景轉白
            rgb_img = Image.new("RGB", img.size, (255, 255, 255))
            rgb_img.paste(
                img,
                mask=img.split()[3] if img.mode == "RGBA" else None,
            )
            rgb_img.save(save_path, format="JPEG", quality=95)
          else:
            img.convert("RGB").save(save_path, format="JPEG", quality=95)

        # 一般格式轉換 (PNG, WEBP, BMP 等)
        else:
          img.save(save_path, format=target_format)

      messagebox.showinfo("成功", f"檔案已成功轉換並儲存至：\n{save_path}")

    except Exception as e:
      messagebox.showerror("轉檔失敗", f"發生錯誤：{str(e)}")


if __name__ == "__main__":
  root = tk.Tk()
  app = ImageConverterApp(root)
  root.mainloop()
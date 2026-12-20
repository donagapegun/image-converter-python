# 🖼️ Python 圖片批次轉檔小工具 (Image Converter GUI v2.0)

這是一個使用 Python **Tkinter**、**Pillow** 與 **tkinterdnd2** 開發的輕量級圖形介面（GUI）圖片轉檔小工具。支援**拖曳上傳**與**批次轉檔**，無須透過繁雜的指令即可一次將多張圖片快速轉換為多種常用格式，特別針對 Windows 圖標（`.ico`）與透明背景轉 JPG 做了優化處理。

## ✨ 功能特色

- **拖曳上傳與批次轉檔 (v2.0 新增)**：
  - 直接將單張圖片、多張圖片或整個資料夾**拖曳進視窗**即可加入清單。
  - 支援複選檔案、一鍵匯入整個資料夾、即時進度條與轉檔結果統計。
- **多種格式支援**：支援將常見圖片（PNG, JPG, JPEG, WEBP, BMP, TIFF）轉換為：
  - **ICO**（自動內嵌 `256x256`、`128x128`、`64x64`、`48x48`、`32x32`、`16x16` 多尺寸圖層，適合用於應用程式或網站圖標）
  - **PNG**
  - **JPG / JPEG**（自動將 RGBA 透明背景填充為白色底圖，避免轉檔後變黑底）
  - **WEBP**
  - **BMP**
- **本地端離線運作**：所有圖片處理皆在本地電腦完成，無須上傳網路，安全且快速。

---

## 🛠️ 環境需求與安裝

1. **確保已安裝 Python 3.x**（Tkinter 通常已隨 Python 內建）。
2. **下載本專案**：
   ```bash
   git clone https://github.com/donagapegun/image-converter-python.git
   cd image-converter-python
   ```
3. **安裝必要套件（Pillow、tkinterdnd2）**：
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 使用方式

在終端機（Terminal / CMD）中執行主程式：

```bash
python image_converter.py
```

1. **加入圖片**：直接將圖片或資料夾拖曳到清單框中，或點擊 **「選擇圖片 (可複選)」** / **「選擇整個資料夾」**。
2. **選擇格式**：在下拉選單中選擇目標 **「輸出格式」**（如 `ICO`, `JPG`, `WEBP` 等）。
3. **開始轉檔**：點擊 **「開始批次轉檔」**，選擇轉檔後的儲存資料夾即可完成！

---

## 📦 進階：打包成獨立 `.exe` 執行檔

如果你想把這個工具分享給沒有安裝 Python 的電腦使用，可以使用 `PyInstaller` 打包：

```bash
pip install pyinstaller
pyinstaller -w -F --collect-all tkinterdnd2 image_converter.py
```

- `-w`：執行時不顯示黑色的命令提示字元視窗。
- `-F`：打包成單一獨立執行檔（檔案會產生在 `dist/` 資料夾內）。
- `--collect-all tkinterdnd2`：確保將拖曳功能所需的 `tkdnd` 資源檔一併打包進去，避免執行時發生錯誤。

---

## 📝 授權條款 (License)

本專案採用 [MIT License](LICENSE) 授權，歡迎自由使用、修改與分享。
```markdown
# 🖼️ Python 圖片轉檔小工具 (Image Converter GUI)

這是一個使用 Python **Tkinter** 與 **Pillow** 開發的輕量級圖形介面（GUI）圖片轉檔小工具。無須透過繁雜的指令，只需點選按鈕即可將圖片快速轉換為多種常用格式，特別針對 Windows 圖標（`.ico`）與透明背景轉 JPG 做了優化處理。

## ✨ 功能特色

* **多種格式支援**：支援將常見圖片（PNG, JPG, JPEG, WEBP, BMP, TIFF）轉換為：
  * **ICO**（自動內嵌 `256x256`、`128x128`、`64x64`、`48x48`、`32x32`、`16x16` 多尺寸圖層，適合用於應用程式或網站圖標）
  * **PNG**
  * **JPG / JPEG**（自動將 RGBA 透明背景填充為白色底圖，避免轉檔後變黑底）
  * **WEBP**
  * **BMP**
* **直覺的圖形介面**：內建原生檔案選擇與另存新檔視窗，開箱即用。
* **本地端離線運作**：所有圖片處理皆在本地電腦完成，無須上傳網路，安全且快速。

---

## 🛠️ 環境需求與安裝

1. **確保已安裝 Python 3.x**（Tkinter 通常已隨 Python 內建）。
2. **下載本專案**：
   ```bash
   git clone [https://github.com/donagapegun/image-converter-python.git](https://github.com/donagapegun/image-converter-python.git)
   cd image-converter-python

```

3. **安裝必要套件（Pillow）**：
```bash
pip install -r requirements.txt

```



---

## 🚀 使用方式

在終端機（Terminal / CMD）中執行主程式：

```bash
python image_converter.py

```

1. 點擊 **「選擇原始圖片」** 載入你要轉換的檔案。
2. 在下拉選單中選擇目標 **「輸出格式」**（如 `ICO`, `JPG`, `WEBP` 等）。
3. 點擊 **「開始轉檔」**，選擇儲存位置與檔名即可完成！

---

## 📦 進階：打包成獨立 `.exe` 執行檔

如果你想把這個工具分享給沒有安裝 Python 的電腦使用，可以使用 `PyInstaller` 打包：

```bash
pip install pyinstaller
pyinstaller -w -F image_converter.py

```

* `-w`：執行時不顯示黑色的命令提示字元視窗。
* `-F`：打包成單一獨立執行檔（檔案會產生在 `dist/` 資料夾內）。

---

## 📝 授權條款 (License)

本專案採用 [MIT License](https://www.google.com/search?q=LICENSE) 授權，歡迎自由使用、修改與分享。

```

```
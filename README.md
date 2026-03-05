# AI 英語學習系統

一個基於 Flask 的 AI 英語學習應用程式，可以解析圖片中的英文內容並提供學習筆記。

## 功能特色

- 📸 **圖片 OCR 解析**：上傳英文圖片，系統會自動辨識文字並生成學習筆記
- 📺 **YouTube 影片摘要**：輸入 YouTube 網址，獲取影片重點摘要
- 🤖 **AI 分析**：使用 Google Gemini AI 提供專業的英文學習指導
- 📝 **分頁顯示**：將分析結果分類顯示在不同分頁中

## 本地開發

### 環境需求

- Python 3.9+
- Tesseract OCR

### 安裝步驟

1. 複製專案：
```bash
git clone <your-repo-url>
cd ai-english-learning
```

2. 建立虛擬環境：
```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
# 或
source .venv/bin/activate  # macOS/Linux
```

3. 安裝依賴：
```bash
pip install -r requirements.txt
```

4. 安裝 Tesseract OCR：
   - Windows：下載並安裝 [Tesseract](https://github.com/UB-Mannheim/tesseract/wiki)
   - 更新 `app.py` 中的 Tesseract 路徑

5. 設定環境變數：
```bash
cp .env.example .env
# 編輯 .env 檔案，填入您的 Google Gemini API 金鑰
```

6. 運行應用程式：
```bash
python app.py
```

7. 開啟瀏覽器訪問 `http://127.0.0.1:5000`

## 部署到雲端

### 選項 1: Heroku 部署

1. 註冊 [Heroku](https://www.heroku.com/) 帳號

2. 安裝 Heroku CLI：
```bash
# 下載並安裝 Heroku CLI
```

3. 登入 Heroku：
```bash
heroku login
```

4. 建立 Heroku 應用程式：
```bash
heroku create your-app-name
```

5. 設定環境變數：
```bash
heroku config:set GEMINI_API_KEY=your-gemini-api-key
```

6. 部署：
```bash
git add .
git commit -m "Initial commit"
git push heroku main
```

7. 開啟應用程式：
```bash
heroku open
```

### 選項 2: Railway 部署

1. 註冊 [Railway](https://railway.app/) 帳號

2. 連接 GitHub 儲存庫

3. Railway 會自動偵測 Flask 應用程式

4. 設定環境變數：
   - 在 Railway 控制台中設定 `GEMINI_API_KEY`

5. 部署完成後即可訪問

### 選項 3: Render 部署

1. 註冊 [Render](https://render.com/) 帳號

2. 連接 GitHub 儲存庫

3. 選擇 "Web Service"

4. 設定：
   - Runtime: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

5. 設定環境變數 `GEMINI_API_KEY`

6. 部署

## 環境變數

| 變數名稱 | 說明 | 必要性 |
|---------|------|--------|
| `GEMINI_API_KEY` | Google Gemini API 金鑰 | 必要 |

## 技術架構

- **後端**: Flask
- **AI**: Google Gemini 2.5 Flash
- **OCR**: Tesseract
- **前端**: HTML/CSS/JavaScript
- **資料庫**: SQLite

## 授權

MIT License
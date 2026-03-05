from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import pytesseract
from PIL import Image
from youtube_transcript_api import YouTubeTranscriptApi
import config
import os
from dotenv import load_dotenv

# 載入環境變數
load_dotenv()

import sqlite3

def init_db():
    conn = sqlite3.connect('words.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT UNIQUE,
            definition TEXT,
            example TEXT,
            familiarity INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

init_db() # 啟動時建立資料庫

app = Flask(__name__)

# 1. 設定 Tesseract OCR 路徑 (請確保此路徑與你安裝的一致)
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# 2. 設定 Gemini API
genai.configure(api_key=config.GEMINI_API_KEY)

# 使用最新的支援模型 - gemini-2.5-flash 是最新且穩定的選擇
MODEL_NAME = "gemini-2.5-flash" 
model = genai.GenerativeModel(MODEL_NAME)

@app.route("/")
def home():
    return render_template("index.html")

# --- 功能 1：OCR 課文解析 ---
@app.route("/analyze", methods=["POST"])
def analyze():
    print("/analyze called")
    if "image" not in request.files:
        print("no image in request.files", request.files)
        return jsonify({"error": "未偵測到上傳圖片"}), 400

    files = request.files.getlist("image")
    if not files or all(file.filename == '' for file in files):
        return jsonify({"error": "未選擇任何圖片"}), 400

    combined_text = ""
    combined_analysis = ""

    for file in files:
        try:
            # 3. 執行 OCR 辨識
            img = Image.open(file)
            # 這裡建議加入 lang='eng' 確保辨識英文
            text = pytesseract.image_to_string(img, lang='eng')

            if not text.strip():
                combined_text += f"\n--- 圖片 {file.filename} ---\n❌ OCR 辨識失敗：圖片中找不到清楚的英文文字，請更換清晰的圖片。\n"
                continue

            combined_text += f"\n--- 圖片 {file.filename} ---\n{text}\n"

            # 4. 呼叫 Gemini 解析每個圖片的文字
            prompt = f"""
            你是一位專業的英文老師。
            請根據以下由 OCR 辨識出的英文內容，整理成一份學習筆記：
            
            {text}
            
            請包含以下內容（請用繁體中文回答）：
            1. 整理後的英文正確全文
            2. 中文翻譯
            3. 重點單字 (含詞性與例句)
            4. 文法要點解析
            5. 三題隨堂練習
            """

            try:
                response = model.generate_content(prompt)
                combined_analysis += f"\n=== 圖片 {file.filename} 的分析 ===\n{response.text}\n"
            except Exception as ai_err:
                print(f"AI Error for {file.filename}: {ai_err}")
                combined_analysis += f"\n=== 圖片 {file.filename} 的分析 ===\n❌ Gemini AI 呼叫失敗：{str(ai_err)}\n"

        except Exception as e:
            print(f"System Error for {file.filename}: {e}")
            combined_text += f"\n--- 圖片 {file.filename} ---\n❌ 系統錯誤：{str(e)}\n"
            combined_analysis += f"\n=== 圖片 {file.filename} 的分析 ===\n❌ 系統錯誤：{str(e)}\n"

    if not combined_text.strip():
        return jsonify({"analysis": "所有圖片均無法辨識文字。"})

    return jsonify({
        "lesson": combined_text,
        "analysis": combined_analysis
    })

# --- 功能 2：YouTube 影片摘要 ---
@app.route("/summarize_yt", methods=["POST"])
def summarize_yt():
    data = request.json
    video_url = data.get("url")
    
    if not video_url:
        return jsonify({"error": "請提供 YouTube 網址"}), 400
    
    # 從網址提取 Video ID (處理 v= 參數或短網址格式)
    try:
        if "v=" in video_url:
            video_id = video_url.split("v=")[1].split("&")[0]
        elif "youtu.be/" in video_url:
            video_id = video_url.split("youtu.be/")[1].split("?")[0]
        else:
            video_id = video_url.split("/")[-1]

        # 抓取字幕 (優先嘗試英文與繁體中文)
        api = YouTubeTranscriptApi()
        transcript_list = api.fetch(video_id, languages=['en', 'zh-TW'])
        full_text = " ".join([t.text for t in transcript_list])

        prompt = f"請將以下英文教學影片的字幕內容整理成繁體中文摘要，並列出 3 個學習重點：\n\n{full_text}"
        response = model.generate_content(prompt)

        return jsonify({"summary": response.text})
    except Exception as e:
        print(f"YouTube Error: {e}")
        return jsonify({"error": f"無法抓取影片字幕或產生摘要：{str(e)}"}), 400

if __name__ == "__main__":
    # 生產環境使用環境變數 PORT，預設 5000
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
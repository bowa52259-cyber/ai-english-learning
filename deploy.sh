#!/bin/bash

echo "🚀 AI 英語學習系統部署腳本"
echo "============================"

# 檢查是否安裝了 git
if ! command -v git &> /dev/null; then
    echo "❌ 請先安裝 Git"
    exit 1
fi

# 檢查是否安裝了 heroku CLI
if ! command -v heroku &> /dev/null; then
    echo "⚠️  未偵測到 Heroku CLI，請先安裝："
    echo "   Windows: https://devcenter.heroku.com/articles/heroku-cli#download-and-install"
    echo "   macOS: brew install heroku/brew/heroku"
    echo "   Linux: snap install heroku --classic"
    echo ""
    read -p "是否繼續？ (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# 檢查是否已登入 Heroku
if ! heroku auth:whoami &> /dev/null; then
    echo "🔐 請登入 Heroku："
    heroku login
fi

# 建立 Heroku 應用程式
read -p "輸入應用程式名稱 (留空自動生成): " app_name
if [ -z "$app_name" ]; then
    app_name="ai-english-learning-$(date +%s)"
fi

echo "📦 建立 Heroku 應用程式: $app_name"
heroku create $app_name

# 設定環境變數
read -p "輸入您的 Google Gemini API 金鑰: " gemini_key
heroku config:set GEMINI_API_KEY=$gemini_key -a $app_name

# 部署
echo "🚀 開始部署..."
git add .
git commit -m "Deploy to Heroku"
git push heroku main

# 開啟應用程式
echo "✅ 部署完成！"
echo "🌐 應用程式網址: https://$app_name.herokuapp.com"
heroku open -a $app_name

echo ""
echo "📝 記得："
echo "   - 在 Heroku 控制台設定環境變數"
echo "   - 確保 Tesseract OCR 正確安裝"
echo "   - 監控應用程式日誌: heroku logs --tail -a $app_name"
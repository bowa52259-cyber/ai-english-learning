@echo off
echo 🚀 AI 英語學習系統部署腳本
echo ================================

REM 檢查是否安裝了 git
git --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 請先安裝 Git
    pause
    exit /b 1
)

REM 檢查是否安裝了 heroku CLI
heroku --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  未偵測到 Heroku CLI，請先安裝：
    echo    下載網址: https://devcenter.heroku.com/articles/heroku-cli
    echo.
    set /p choice="是否繼續？ (y/N): "
    if not "!choice!"=="y" if not "!choice!"=="Y" (
        exit /b 1
    )
)

REM 檢查是否已登入 Heroku
heroku auth:whoami >nul 2>&1
if errorlevel 1 (
    echo 🔐 請登入 Heroku：
    heroku login
)

REM 建立 Heroku 應用程式
set /p app_name="輸入應用程式名稱 (留空自動生成): "
if "%app_name%"=="" (
    for /f "tokens=2 delims==" %%i in ('wmic os get localdatetime /value') do set datetime=%%i
    set app_name=ai-english-learning-%datetime:~0,14%
)

echo 📦 建立 Heroku 應用程式: %app_name%
heroku create %app_name%

REM 設定環境變數
set /p gemini_key="輸入您的 Google Gemini API 金鑰: "
heroku config:set GEMINI_API_KEY=%gemini_key% -a %app_name%

REM 部署
echo 🚀 開始部署...
git add .
git commit -m "Deploy to Heroku"
git push heroku main

REM 開啟應用程式
echo ✅ 部署完成！
echo 🌐 應用程式網址: https://%app_name%.herokuapp.com
heroku open -a %app_name%

echo.
echo 📝 記得：
echo    - 在 Heroku 控制台設定環境變數
echo    - 確保 Tesseract OCR 正確安裝
echo    - 監控應用程式日誌: heroku logs --tail -a %app_name%

pause
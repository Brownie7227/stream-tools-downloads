@echo off
:: Gives everyone their Discord jumpscares back for today. If Fortnite Chaos is running it does the reset, so
:: it can post "Jumpscares Reset @everyone" in Discord when that's switched on (test panel > Jumpscares).
curl -s -f -X POST "http://127.0.0.1:8766/jumpscares/reset?user=reset-jumpscare.bat" >nul 2>nul && exit /b
del /f /q "%~dp0Tiktok Jumpscare\jumpscare-state.json" 2>nul
exit /b

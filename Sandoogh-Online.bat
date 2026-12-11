@echo off
rem ============================================================
rem  اجرای نسخه «آنلاین» صندوق ساختمان روی ویندوز
rem  وقتی برنامه را روی GitHub Pages (یا هر هاستی) منتشر کردید،
rem  فقط آدرس پایین را جای ADRESS-INJA قرار دهید و ذخیره کنید.
rem
rem  چرا این فایل؟ چون با گوشی‌تان همان آدرس را باز می‌کنید و
rem  هر دو دستگاه «یک اپ» با همگام‌سازی خودکار خواهند بود.
rem  داده‌ها در پوشه .sandogh-online کنار همین فایل ذخیره می‌شود.
rem ============================================================
setlocal
set "APPURL=https://rezaiarash1-commits.github.io/sandoogh/"
set "PROF=%~dp0.sandogh-online"

set "EDGE1=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
set "EDGE2=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
set "CHR1=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
set "CHR2=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"

if exist "%EDGE1%" start "" "%EDGE1%" --app="%APPURL%" --user-data-dir="%PROF%" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%EDGE2%" start "" "%EDGE2%" --app="%APPURL%" --user-data-dir="%PROF%" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%CHR1%"  start "" "%CHR1%"  --app="%APPURL%" --user-data-dir="%PROF%" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%CHR2%"  start "" "%CHR2%"  --app="%APPURL%" --user-data-dir="%PROF%" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b

rem اگر هیچ‌کدام نبود: با مرورگر پیش‌فرض باز می‌شود
start "" "%APPURL%"

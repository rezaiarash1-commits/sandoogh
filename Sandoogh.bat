@echo off
rem ============================================================
rem  اجرای «صندوق ساختمان» به‌صورت اپ مستقل روی ویندوز
rem  - پنجره مخصوص اپ (بدون نوار آدرس مرورگر)
rem  - داده‌ها در پوشه .sandogh-profile کنار همین فایل ذخیره می‌شود
rem    (پس به پروفایل اصلی مرورگر شما کاری ندارد)
rem  - برای بستن کامل و ریست داده‌ها: پوشه .sandogh-profile را پاک کنید
rem ============================================================
setlocal
set "APPDIR=%~dp0"

set "EDGE1=%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe"
set "EDGE2=%ProgramFiles%\Microsoft\Edge\Application\msedge.exe"
set "CHR1=%ProgramFiles%\Google\Chrome\Application\chrome.exe"
set "CHR2=%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
set "CHR3=%LocalAppData%\Google\Chrome\Application\chrome.exe"

if exist "%EDGE1%" start "" "%EDGE1%" --app="%APPDIR%index.html" --user-data-dir="%APPDIR%.sandogh-profile" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%EDGE2%" start "" "%EDGE2%" --app="%APPDIR%index.html" --user-data-dir="%APPDIR%.sandogh-profile" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%CHR1%"  start "" "%CHR1%"  --app="%APPDIR%index.html" --user-data-dir="%APPDIR%.sandogh-profile" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%CHR2%"  start "" "%CHR2%"  --app="%APPDIR%index.html" --user-data-dir="%APPDIR%.sandogh-profile" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b
if exist "%CHR3%"  start "" "%CHR3%"  --app="%APPDIR%index.html" --user-data-dir="%APPDIR%.sandogh-profile" --window-size=440,920 --no-first-run --no-default-browser-check & exit /b

rem اگر هیچ‌کدام نبود: با مرورگر پیش‌فرض باز می‌شود
start "" "%APPDIR%index.html"

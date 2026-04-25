@echo off
title DataMind AI - Auto-Start Setup
color 0B

echo.
echo  ============================================
echo   DataMind AI - Windows Auto-Start Setup
echo   Run this ONCE to auto-start on every login
echo  ============================================
echo.

:: Get the full path of start_datamind.bat
set "SCRIPT_PATH=%~dp0start_datamind.bat"
set "STARTUP_DIR=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"

echo  Adding DataMind to Windows startup...
echo.

:: Create a .bat shortcut in the Windows Startup folder
echo @echo off > "%STARTUP_DIR%\DataMind_AutoStart.bat"
echo start /min "" cmd /c "%SCRIPT_PATH%" >> "%STARTUP_DIR%\DataMind_AutoStart.bat"

if exist "%STARTUP_DIR%\DataMind_AutoStart.bat" (
    echo  [SUCCESS] DataMind will now start automatically on every Windows login!
    echo.
    echo  Startup file created at:
    echo  %STARTUP_DIR%\DataMind_AutoStart.bat
    echo.
    echo  To REMOVE auto-start later, just delete that file.
) else (
    echo  [ERROR] Could not create startup entry. Try running as Administrator.
)

echo.
echo  ============================================
echo   Done! Restart your PC to test auto-start.
echo  ============================================
echo.
pause

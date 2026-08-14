@echo off
setlocal
py -3 "%~dp0scripts\manage-install.py" uninstall --apply %*
set "exit_code=%ERRORLEVEL%"
echo.
pause
endlocal & exit /b %exit_code%

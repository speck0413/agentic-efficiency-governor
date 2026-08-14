@echo off
setlocal
py -3 "%~dp0scripts\manage-install.py" install --apply %*
set "exit_code=%ERRORLEVEL%"
echo.
pause
endlocal & exit /b %exit_code%

@echo off
:: slop-clear GUI - Simple metadata stripper for Windows
:: Just double-click this file to launch the application

rem Get the directory where this batch file lives
for %%F in ("%~dp0") do set "SCRIPT_DIR=%%~F"

rem Run the Python GUI application
python "%SCRIPT_DIR%\\slop-clear-gui.py"

rem Pause to keep window open if python exits (optional)
rem pause
@echo off
:: slop-clear.bat - Strip metadata from images to avoid AI content detection
:: Usage: slop-clear.bat [image1] [image2] ...
::        slop-clear.bat (run from directory with images)

rem Get the directory where this batch file lives
for %%F in ("%~dp0") do set "SCRIPT_DIR=%%~F"

rem Run the Python tool, passing all arguments with proper quoting
python "%SCRIPT_DIR%\\tool.py" %*
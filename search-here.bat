@echo off
REM Search in Current Folder - Place this file anywhere
REM It will search all files in the folder where you run it

setlocal enabledelayedexpansion

set "WSL_SCRIPT_PATH=/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py"

echo ======================================
echo    SEARCH CURRENT FOLDER
echo ======================================
echo.
echo Searching in: %CD%
echo.
echo Select search mode:
echo 1. Keyword Search (AND logic)
echo 2. Phrase Search (exact match)
echo 3. Exit
echo.

set /p mode="Enter choice (1-3): "

if "%mode%"=="3" exit
if "%mode%"=="1" goto keyword
if "%mode%"=="2" goto phrase
echo Invalid choice!
pause
exit

:keyword
set /p query="Enter keywords: "
wsl python3 "%WSL_SCRIPT_PATH%" --dir "%CD%" 1 "%query%"
echo.
echo Press any key to search again, or close window to exit...
pause > nul
cls
goto :search_current
exit

:phrase
set /p query="Enter phrase: "
wsl python3 "%WSL_SCRIPT_PATH%" --dir "%CD%" 2 "%query%"
echo.
echo Press any key to search again, or close window to exit...
pause > nul
cls
goto :search_current
exit

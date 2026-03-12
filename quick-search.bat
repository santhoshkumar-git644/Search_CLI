@echo off
REM Quick Search GUI for File Manager
REM Double-click this file from any folder to search

echo ======================================
echo    SEARCH ENGINE - Quick Search
echo ======================================
echo.
echo Current folder: %CD%
echo.
echo Select search location:
echo 1. Search current folder (%CD%)
echo 2. Search data/documents (default)
echo 3. Exit
echo.

set /p location="Enter choice (1-3): "

if "%location%"=="3" exit
if "%location%"=="1" goto search_current
if "%location%"=="2" goto search_default
echo Invalid choice!
pause
exit

:search_current
set "SEARCH_DIR=%CD%"
goto select_mode

:search_default
set "SEARCH_DIR="
goto select_mode

:select_mode
echo.
echo Select search mode:
echo 1. Keyword Search (AND logic)
echo 2. Phrase Search (exact match)
echo.

set /p mode="Enter choice (1-2): "

if "%mode%"=="1" goto keyword
if "%mode%"=="2" goto phrase
echo Invalid choice!
pause
exit

:keyword
set /p query="Enter keywords: "
if defined SEARCH_DIR (
    wsl python3 "/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py" --dir "%SEARCH_DIR%" 1 "%query%"
) else (
    wsl python3 "/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py" 1 "%query%"
)
pause
exit

:phrase
set /p query="Enter phrase: "
if defined SEARCH_DIR (
    wsl python3 "/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py" --dir "%SEARCH_DIR%" 2 "%query%"
) else (
    wsl python3 "/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py" 2 "%query%"
)
pause
exit

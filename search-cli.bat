@echo off
REM Search Engine CLI - Windows Batch Wrapper
REM This allows running search-cli from Windows File Explorer/CMD

setlocal enabledelayedexpansion

REM Get the directory where this batch file is located
set "SCRIPT_DIR=%~dp0"
set "WSL_SCRIPT_PATH=/mnt/c/Users/SANGAMESHWAR/OneDrive - International Institute of Information Technology/Documents/COMPUTER-PROJECT/search-engine/search-cli.py"

REM Check if arguments are provided
if "%~1"=="" (
    REM No arguments - run interactive mode
    wsl python3 "%WSL_SCRIPT_PATH%"
) else (
    REM Pass all arguments directly (supports simple queries, 1/2 modes, --dir flag, etc.)
    wsl python3 "%WSL_SCRIPT_PATH%" %*
)

pause

# Installation Guide

Quick setup instructions for Linux/WSL and Windows.

## Linux / WSL / macOS

### Automatic Installation (Recommended)

```bash
# Navigate to search-engine directory
cd /path/to/search-engine

# Run installation script
chmod +x install.sh
./install.sh
```

The script will:
1. Make scripts executable
2. Add alias to your `.bashrc`
3. Reload shell configuration

### Manual Installation

```bash
# Add alias to .bashrc (or .zshrc for zsh)
echo 'alias search-cli="python3 /full/path/to/search-cli.py"' >> ~/.bashrc

# Reload configuration
source ~/.bashrc

# Test it
search-cli algorithm
```

### Verify Installation

```bash
# Check alias exists
alias | grep search-cli

# Test search
cd ~
search-cli test
```

## Windows

### Method 1: Context Menu Integration (Recommended)

1. Navigate to `search-engine` folder in File Explorer
2. Double-click `add-to-context-menu.reg`
3. Click "Yes" to add to registry
4. Now you can right-click in any folder → "Search Here"

**To remove:**
- Double-click `remove-from-context-menu.reg`

### Method 2: Command Line (CMD/PowerShell)

**Using batch file directly:**
```cmd
cd C:\path\to\search-engine
search-cli.bat algorithm
```

**Add to PATH (optional):**
1. Press `Win + X` → System → Advanced system settings
2. Click "Environment Variables"
3. Under "User variables", select "Path" → Edit
4. Click "New" and add: `C:\full\path\to\search-engine`
5. Click OK on all dialogs
6. Open new CMD/PowerShell and run: `search-cli.bat algorithm`

### Method 3: Desktop Shortcut

1. Right-click Desktop → New → Shortcut
2. Browse to `search-here.bat` or `quick-search.bat`
3. Name it "Search Files"
4. Double-click to search

## Verification

After installation, test with:

**Linux/WSL/macOS:**
```bash
cd /any/directory
search-cli algorithm
search-cli "binary search"
```

**Windows (CMD/PowerShell):**
```cmd
cd C:\any\directory
search-cli.bat algorithm
search-cli.bat "binary search"
```

**Windows (Context Menu):**
1. Open any folder in File Explorer
2. Right-click in empty space
3. Select "Search Here"
4. Enter search query

## Troubleshooting

### Linux/WSL

**"command not found":**
```bash
# Reload shell
source ~/.bashrc

# Or check if Python3 is installed
python3 --version

# Check alias
alias | grep search-cli
```

**Python not found:**
```bash
# Ubuntu/Debian
sudo apt update
sudo apt install python3

# macOS
brew install python3
```

### Windows

**"WSL not found" error:**
- Make sure WSL is installed
- Install from PowerShell (admin): `wsl --install`

**Batch file closes immediately:**
- Right-click `search-cli.bat` → Edit
- Check file paths are correct

**Registry file doesn't work:**
- Right-click `add-to-context-menu.reg` → "Run as administrator"

## Uninstallation

### Linux/WSL/macOS

Remove alias from `.bashrc`:
```bash
nano ~/.bashrc
# Delete the line: alias search-cli="..."
source ~/.bashrc
```

### Windows

**Remove context menu:**
- Double-click `remove-from-context-menu.reg`

**Remove from PATH:**
1. Win + X → System → Environment Variables
2. Edit "Path", remove search-engine entry

**Delete files:**
- Simply delete the search-engine folder

## Requirements

- **Python**: 3.6 or higher
- **Operating System**: Linux, macOS, Windows (with WSL for batch files)
- **Dependencies**: None (uses Python standard library only)
- **Disk Space**: < 1 MB

## Next Steps

After installation:
1. Read [README.md](README.md) for usage examples
2. Try: `search-cli algorithm` in any directory
3. Try: `search-cli "exact phrase"` for line numbers
4. Use `search-cli help` for all options

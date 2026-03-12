#!/bin/bash
# Search Engine CLI - Installation Script

echo "=========================================="
echo "Search Engine CLI - Installation"
echo "=========================================="
echo ""

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Make executable
chmod +x "$SCRIPT_DIR/search-cli.py" 2>/dev/null

# Detect shell config
SHELL_RC=""
if [ -f "$HOME/.bashrc" ]; then
    SHELL_RC="$HOME/.bashrc"
elif [ -f "$HOME/.zshrc" ]; then
    SHELL_RC="$HOME/.zshrc"
else
    echo "⚠ Could not find .bashrc or .zshrc"
    exit 1
fi

# Check if alias already exists
if grep -q "alias search-cli=" "$SHELL_RC" 2>/dev/null; then
    echo "✓ Alias already exists in $SHELL_RC"
    echo ""
    echo "To update, remove old alias and run this script again"
    exit 0
fi

# Add alias
echo "" >> "$SHELL_RC"
echo "# Search Engine CLI" >> "$SHELL_RC"
echo "alias search-cli='python3 \"$SCRIPT_DIR/search-cli.py\"'" >> "$SHELL_RC"

echo "✓ Installation complete!"
echo ""
echo "Activate the alias:"
echo "  source $SHELL_RC"
echo ""
echo "Or open a new terminal window"
echo ""
echo "Usage:"
echo "  search-cli algorithm"
echo "  search-cli \"binary search\""
echo "  search-cli --help"
echo ""


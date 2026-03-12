# Search Engine CLI

A fast, intelligent file search tool with TF-IDF ranking and phrase matching. Search any directory from your terminal with automatic line number detection.

## 🚀 Features

- **Smart Search**: Automatically detects keyword vs phrase search
- **Recursive**: Searches all subdirectories
- **Fast Indexing**: TF-IDF ranking for relevant results
- **Line Numbers**: Exact line locations for phrase matches
- **Multiple File Types**: .txt, .py, .c, .cpp, .java, .js, .h, .hpp, .cs, .go, .rb, .php
- **Portable**: Works from any directory

## 📦 Installation

### Linux/WSL (One-Line Setup)

```bash
cd path/to/search-engine
chmod +x install.sh
./install.sh
```

Or manually:

```bash
echo 'alias search-cli="python3 /full/path/to/search-cli.py"' >> ~/.bashrc
source ~/.bashrc
```

### Windows (File Manager Integration)

1. **Add to Right-Click Menu** (Recommended):
   - Double-click `add-to-context-menu.reg`
   - Now right-click any folder → "Search Here"

2. **Command Prompt/PowerShell**:
   - Use `search-cli.bat` from the search-engine folder

## 🎯 Usage

### Basic Search

```bash
# Navigate to any directory
cd /path/to/your/project

# Keyword search (finds files with all words)
search-cli algorithm
search-cli linked list
search-cli malloc memory

# Phrase search (exact match with line numbers)
search-cli "binary search"
search-cli "function main"
search-cli "public class"
```

### Advanced Options

```bash
# Search specific directory
search-cli --dir ~/Desktop algorithm
search-cli --dir /path/to/project "function"

# Search data/documents folder (legacy mode)
search-cli --default algorithm

# Interactive mode
search-cli
```

## 📖 Examples

### Keyword Search
Finds files containing ALL keywords (AND logic):

```bash
$ search-cli linked list
🔍 Keyword Search: 'linked list'
Found 1 result(s):

1. sample.c
   Path: /path/to/sample.c
```

### Phrase Search
Finds exact phrase with line numbers:

```bash
$ search-cli "binary search"

======================================================================
Phrase Search for: "binary search"
Search Type: EXACT
Found in: 2 document(s)
======================================================================

📄 sample.py
   Found 1 exact match(es):
   Line 16: """Binary search algorithm for sorted arrays."""

📄 algorithms.cpp
   Found 1 exact match(es):
   Line 42: // Binary search implementation
```

### Interactive Mode

```bash
$ search-cli

======================================================================
INTERACTIVE MODE
======================================================================

Commands:
  <query>       - Keyword search
  "<phrase>"    - Phrase search with line numbers
  stats         - Show statistics
  help          - Show help
  quit          - Exit

search> algorithm
🔍 Keyword Search: 'algorithm'
Found 3 result(s):
  1. sort.py
  2. search.cpp
  3. tree.java

search> "merge sort"
📄 sort.py
   Line 45: def merge_sort(arr):

search> quit
✓ Goodbye!
```

## 🔧 How It Works

1. **Indexing**: Recursively scans all supported files in target directory
2. **Tokenization**: Breaks text into words, removes stop words
3. **Inverted Index**: Maps words to documents for fast lookup
4. **TF-IDF Ranking**: Ranks results by relevance
5. **Phrase Matching**: Finds exact phrases and returns line numbers

## 📁 Project Structure

```
search-engine/
├── search-cli.py           # Main CLI entry point
├── search-cli.bat          # Windows batch wrapper
├── search-here.bat         # Search current folder (Windows)
├── add-to-context-menu.reg # Windows context menu integration
├── install.sh              # Linux/WSL installation script
├── requirements.txt        # Python dependencies
├── src/
│   ├── search_engine.py    # Core search logic
│   ├── inverted_index.py   # Inverted index implementation
│   ├── tfidf_ranker.py     # TF-IDF ranking
│   └── tokenizer.py        # Text tokenization
├── tests/
│   └── test_search_engine.py
└── data/
    └── documents/          # Sample documents
```

## 🛠️ Requirements

- Python 3.6+
- No external dependencies (uses standard library only)

## 💡 Tips

1. **Use quotes for phrases**: `search-cli "exact phrase"` ensures phrase search with line numbers
2. **Multi-word keywords**: `search-cli word1 word2` finds files with BOTH words (AND logic)
3. **Search anywhere**: Command automatically searches current directory and subdirectories
4. **Windows users**: Use context menu (right-click → "Search Here") for quick access

## 🐛 Troubleshooting

**Command not found (Linux/WSL)?**
```bash
source ~/.bashrc  # Reload shell config
# or open a new terminal
```

**No files found?**
- Check you're in the correct directory
- Verify files have supported extensions
- Use `--dir` flag to specify exact path

**Slow searches?**
- Large directories take time to index
- Consider searching specific subdirectories
- Index is built fresh each search (no caching)

## 📄 License

Open source - feel free to use and modify.

## 🤝 Contributing

This is a course project. Suggestions and improvements welcome!

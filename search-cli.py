#!/usr/bin/env python3
"""
Search Engine CLI - Fast file search with TF-IDF ranking
Usage: 
    search-cli <query>         # Keyword search in current directory
    search-cli "phrase"        # Phrase search with line numbers
    search-cli                 # Interactive mode
"""

import sys
import os
from pathlib import Path

# Get the directory where this script is located
SCRIPT_DIR = Path(__file__).parent.absolute()
SRC_DIR = SCRIPT_DIR / 'src'

# Add src to Python path
sys.path.insert(0, str(SRC_DIR))

from search_engine import SearchEngine


def find_search_directory(custom_path=None, use_default=False):
    """
    Find documents directory to search.
    Priority:
    1. custom_path (if provided via --dir flag)
    2. Current working directory (DEFAULT - where you run the command)
    3. data/documents (only if --default flag is used)
    """
    # If custom path provided, use it
    if custom_path:
        custom = Path(custom_path)
        if custom.exists() and custom.is_dir():
            return str(custom)
        else:
            print(f"⚠ Warning: {custom_path} not found, using current directory")
            return str(Path.cwd())
    
    # If --default flag, search for data/documents
    if use_default:
        current = Path.cwd()
        
        # Search upward from current directory
        for _ in range(5):  # Search up to 5 levels
            data_dir = current / 'data' / 'documents'
            if data_dir.exists() and data_dir.is_dir():
                return str(data_dir)
            current = current.parent
        
        # Fallback to script directory
        data_dir = SCRIPT_DIR / 'data' / 'documents'
        if data_dir.exists():
            return str(data_dir)
    
    # DEFAULT: Search current working directory
    return str(Path.cwd())


def print_help():
    """Print usage help."""
    print("\n" + "="*70)
    print("SEARCH ENGINE CLI")
    print("="*70)
    print("\nUsage:")
    print("  search-cli <query>            - Smart search (auto-detects phrase/keyword)")
    print("  search-cli                    - Interactive mode")
    print("  search-cli --dir <path> <q>   - Search specific directory")
    print("  search-cli --default <q>      - Search data/documents folder")
    print("  search-cli help               - Show this help")
    print("\nExamples:")
    print("  cd /path/to/project")
    print("  search-cli algorithm                # Keyword search")
    print("  search-cli \"binary search\"          # Phrase search with line numbers")
    print("  search-cli linked list              # Multi-word keyword (AND logic)")
    print("  search-cli --dir ~/Desktop hello    # Search Desktop")
    print("  search-cli --default algorithm      # Search data/documents")
    print("  search-cli                          # Interactive mode")
    print("\nDEFAULT: Searches current working directory recursively")
    print("Use quotes for exact phrase search with line numbers")
    print("Use --default to search data/documents folder instead")
    print("Use --dir to search any specific folder")
    print("Supports: .txt, .py, .c, .cpp, .java, .js, and more\n")


def main():
    """Main CLI function."""
    
    # Parse command line arguments
    if len(sys.argv) > 1 and sys.argv[1].lower() == 'help':
        print_help()
        return
    
    # Check for --dir and --default flags
    custom_dir = None
    use_default = False
    args = sys.argv[1:]
    
    if '--dir' in args:
        dir_index = args.index('--dir')
        if dir_index + 1 < len(args):
            custom_dir = args[dir_index + 1]
            # Remove --dir and its argument from args
            args = args[:dir_index] + args[dir_index + 2:]
            sys.argv = [sys.argv[0]] + args
    
    if '--default' in args:
        use_default = True
        args = [arg for arg in args if arg != '--default']
        sys.argv = [sys.argv[0]] + args
    
    # Find and index documents
    search_dir = find_search_directory(custom_dir, use_default)
    
    print("\n" + "="*70)
    print("SEARCH ENGINE CLI")
    print("="*70)
    print(f"Searching in: {search_dir}")
    
    # Initialize search engine
    engine = SearchEngine(use_tfidf=True)
    indexed = engine.index_directory(search_dir)
    
    if indexed == 0:
        print(f"\n⚠ No documents found in {search_dir}")
        print("Tip: Run from a directory containing data/documents/ folder")
        return
    
    print(f"✓ Indexed {indexed} file(s)\n")
    
    # Command-line mode
    if len(sys.argv) >= 2:
        first_arg = sys.argv[1]
        
        # Skip if it's just the help command
        if first_arg == 'help':
            return
        
        # Get the query
        query = ' '.join(sys.argv[1:])
        
        # Smart detection: if query contains quotes or is a short phrase, use phrase search
        # Otherwise use keyword search
        if query.startswith('"') and query.endswith('"'):
            # Remove quotes and do phrase search
            query = query[1:-1]
            result = engine.search_smart(query, threshold=0.25)
            engine.print_phrase_results(result)
        elif query.startswith("'") and query.endswith("'"):
            # Remove quotes and do phrase search
            query = query[1:-1]
            result = engine.search_smart(query, threshold=0.25)
            engine.print_phrase_results(result)
        else:
            # Keyword search (AND logic - all words must be present)
            results = engine.search(query, top_k=10)
            print(f"🔍 Keyword Search: '{query}'")
            print(f"Found {len(results)} result(s):\n")
            
            if results:
                for i, r in enumerate(results, 1):
                    filename = r['filename'].split('/')[-1]
                    filepath = r['filename']
                    print(f"{i}. {filename}")
                    print(f"   Path: {filepath}")
            else:
                print("No results found.")
        
        return  # Exit after command-line search
    
    # Interactive mode - only if no arguments provided
    if len(sys.argv) == 1:
        print("="*70)
        print("INTERACTIVE MODE")
        print("="*70)
        print("\nCommands:")
        print("  <query>       - Keyword search (multiple words use AND logic)")
        print("  \"<phrase>\"    - Phrase search with line numbers (use quotes)")
        print("  stats         - Show statistics")
        print("  help          - Show help")
        print("  quit          - Exit")
        print()
        
        while True:
            try:
                user_input = input("search> ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == 'quit':
                    print("\n✓ Goodbye!")
                    break
                
                if user_input.lower() == 'help':
                    print_help()
                    continue
                
                if user_input.lower() == 'stats':
                    engine.print_index_stats()
                    continue
                
                # Smart search detection
                if user_input.startswith('"') and user_input.endswith('"'):
                    # Phrase search
                    query = user_input[1:-1]
                    result = engine.search_smart(query, threshold=0.25)
                    engine.print_phrase_results(result)
                elif user_input.startswith("'") and user_input.endswith("'"):
                    # Phrase search
                    query = user_input[1:-1]
                    result = engine.search_smart(query, threshold=0.25)
                    engine.print_phrase_results(result)
                else:
                    # Keyword search
                    results = engine.search(user_input, top_k=10)
                    print(f"\n🔍 Keyword Search: '{user_input}'")
                    print(f"Found {len(results)} result(s):")
                    
                    if results:
                        for i, r in enumerate(results, 1):
                            filename = r['filename'].split('/')[-1]
                            print(f"  {i}. {filename}")
                    else:
                        print("  No results found.")
                    print()
            
            except KeyboardInterrupt:
                print("\n\n✓ Goodbye!")
                break
            except Exception as e:
                print(f"Error: {e}\n")


if __name__ == "__main__":
    main()

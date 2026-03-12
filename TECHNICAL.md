# Technical Documentation

## Architecture Overview

The search engine follows a classic information retrieval architecture with four main components:

```
┌─────────────┐
│   CLI Layer │  search-cli.py
└──────┬──────┘
       │
┌──────▼──────────┐
│  Search Engine  │  search_engine.py
└────┬─────┬─────┘
     │     │
     │     └──────────┐
     │                │
┌────▼────┐    ┌─────▼────────┐
│Tokenizer│    │Inverted Index│
└─────────┘    └──────┬───────┘
                      │
               ┌──────▼────────┐
               │  TF-IDF Ranker│
               └───────────────┘
```

## Components

### 1. Tokenizer (`src/tokenizer.py`)

**Purpose**: Converts raw text into searchable tokens.

**Process**:
1. Lowercase normalization
2. Remove punctuation
3. Split into words
4. Filter stop words ("the", "a", "is", etc.)
5. Filter by minimum length (default: 2 characters)

**Example**:
```python
Input:  "The Quick-Brown Fox"
Output: ["quick", "brown", "fox"]
```

**Key Methods**:
- `tokenize(text)`: Returns list of tokens
- `tokenize_with_positions(text)`: Returns tokens with their positions

### 2. Inverted Index (`src/inverted_index.py`)

**Purpose**: Maps words to documents for O(1) lookup.

**Data Structure**:
```python
{
    "algorithm": {
        1: {"freq": 3, "positions": [5, 12, 45]},
        3: {"freq": 1, "positions": [23]}
    },
    "search": {
        1: {"freq": 2, "positions": [8, 50]},
        2: {"freq": 4, "positions": [1, 15, 32, 67]}
    }
}
```

**Features**:
- Fast term lookup
- Frequency tracking
- Position tracking for phrase search
- Document content storage for line number extraction
- Boolean AND/OR query support

**Key Methods**:
- `add_document(doc_id, tokens)`: Index a document
- `search(terms)`: Find documents containing terms
- `get_term_frequency(term, doc_id)`: Get TF for ranking

### 3. TF-IDF Ranker (`src/tfidf_ranker.py`)

**Purpose**: Rank search results by relevance.

**TF-IDF Formula**:
```
TF-IDF(term, doc) = TF(term, doc) × IDF(term)

where:
  TF(term, doc) = 1 + log(frequency of term in doc)
  IDF(term) = log(total docs / docs containing term)
```

**Why TF-IDF?**
- **TF (Term Frequency)**: Frequent words in a doc are important
- **IDF (Inverse Document Frequency)**: Rare words across all docs are more valuable
- Common words ("code", "function") get lower scores
- Rare words ("quicksort", "dijkstra") get higher scores

**Example**:
```
Query: "binary search"

Document A: Contains "binary" 5 times, "search" 2 times
Document B: Contains "binary" 1 time, "search" 1 time

Both match, but Document A gets higher TF-IDF score and ranks first.
```

**Key Methods**:
- `compute_idf()`: Precompute IDF for all terms
- `rank_results(query_terms, doc_ids)`: Score and rank documents

### 4. Search Engine (`src/search_engine.py`)

**Purpose**: Orchestrates indexing, searching, and phrase matching.

**Workflow**:

#### Indexing:
```
1. Scan directory recursively
2. For each file:
   - Read content
   - Tokenize text
   - Add to inverted index
   - Store document content
   - Store line-by-line mapping
3. Compute TF-IDF scores
```

#### Keyword Search:
```
1. Tokenize query
2. Look up terms in inverted index
3. Find documents with ALL terms (AND logic)
4. Rank by TF-IDF score
5. Return top-k results
```

#### Phrase Search:
```
1. Normalize phrase (lowercase)
2. Search in document content
3. If exact match:
   - Find all occurrences
   - Extract line numbers
   - Return matches with context
4. If no exact match:
   - Find nearest matches
   - Calculate similarity (%)
   - Return best matches
```

**Key Methods**:
- `index_directory(path)`: Index all files recursively
- `search(query, top_k)`: Keyword search with ranking
- `search_smart(phrase)`: Phrase search with line numbers

### 5. CLI Interface (`search-cli.py`)

**Purpose**: User-friendly command-line interface.

**Features**:
- Automatic search type detection (quotes = phrase, no quotes = keyword)
- Current directory search (default)
- Custom directory search (`--dir` flag)
- Interactive mode
- Cross-platform support (Linux/Windows)

## Algorithms

### Search Algorithm (Keyword)

```python
def search(query, top_k=10):
    # 1. Tokenize query
    tokens = tokenizer.tokenize(query)
    
    # 2. Get candidate documents (AND logic)
    candidates = inverted_index.search(tokens, operator='AND')
    
    # 3. Rank by TF-IDF
    ranked = ranker.rank_results(tokens, candidates)
    
    # 4. Return top-k
    return ranked[:top_k]
```

**Time Complexity**:
- Tokenization: O(q) where q = query length
- Index lookup: O(t) where t = number of tokens
- Ranking: O(n log n) where n = candidate documents
- Total: O(q + t + n log n)

### Phrase Search Algorithm

```python
def search_smart(phrase):
    # 1. Normalize phrase
    normalized = phrase.lower()
    
    # 2. Search in all documents
    for doc_id, content in documents.items():
        content_lower = content.lower()
        
        # 3. Find exact matches
        if normalized in content_lower:
            lines = content.split('\n')
            matches = []
            
            for line_num, line in enumerate(lines, 1):
                if normalized in line.lower():
                    matches.append((line_num, line))
            
            results[doc_id] = matches
    
    return results
```

**Time Complexity**:
- O(d × c) where d = documents, c = average content length
- Uses Python's optimized string search

## Performance Considerations

### Indexing Performance
- **File I/O**: Dominant cost for large files
- **Tokenization**: O(n) where n = total characters
- **Index Building**: O(w) where w = total words
- **Optimization**: Process files in parallel (not implemented)

### Search Performance
- **Inverted Index**: O(1) term lookup
- **AND Queries**: O(min(n1, n2, ...)) where ni = posting list sizes
- **Ranking**: O(n log n) sorting
- **Phrase Search**: Linear scan of content (O(d × c))

### Memory Usage
- **Inverted Index**: O(unique_terms × avg_documents_per_term)
- **Document Storage**: O(total_content_size)
- **Typical**: ~5-10 MB for 1000 small files

## Supported File Types

Extensions: `.txt`, `.py`, `.c`, `.cpp`, `.java`, `.js`, `.h`, `.hpp`, `.cs`, `.go`, `.rb`, `.php`

**Adding New Types**:
Edit `src/search_engine.py`:
```python
supported_extensions = ['*.txt', '*.py', '*.c', ..., '*.newext']
```

## Design Decisions

### Why Rebuild Index Each Search?
- **Simplicity**: No need to track file modifications
- **Freshness**: Always searches latest file content
- **Trade-off**: Fast enough for small-medium projects (<10k files)

### Why Store Full Document Content?
- **Phrase Search**: Enables line number extraction
- **Context**: Shows surrounding code
- **Trade-off**: Higher memory usage

### Why TF-IDF Over Simple Frequency?
- **Better Relevance**: Rare terms matter more
- **Industry Standard**: Used by Google, Elasticsearch
- **Minimal Cost**: Precomputed IDF, fast scoring

### Why No Persistence?
- **Simplicity**: No database dependencies
- **Fast Enough**: Indexing thousands of files takes seconds
- **Future**: Could add SQLite caching

## Future Enhancements

Potential improvements:
1. **Persistent Index**: Cache index in SQLite
2. **Fuzzy Matching**: Handle typos (Levenshtein distance)
3. **Regex Support**: Advanced pattern matching
4. **Parallel Indexing**: Multi-threaded file processing
5. **Web Interface**: Flask/FastAPI GUI
6. **Boolean Queries**: Support OR, NOT operators
7. **Stemming**: "running" matches "run"

## References

- **TF-IDF**: https://en.wikipedia.org/wiki/Tf%E2%80%93idf
- **Inverted Index**: https://en.wikipedia.org/wiki/Inverted_index
- **Information Retrieval**: Manning et al. "Introduction to Information Retrieval"

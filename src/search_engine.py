"""
Mini Google Search Engine - Core implementation.
Integrates tokenization, inverted indexing, and TF-IDF ranking.
"""

import os
import re
from typing import List, Dict, Tuple
from pathlib import Path
from tokenizer import Tokenizer
from inverted_index import InvertedIndex
from tfidf_ranker import TFIDFRanker


class SearchEngine:
    """
    Mini Google Search Engine with indexing and ranking capabilities.
    
    Supports:
    - Document indexing from text files
    - Query processing and tokenization
    - TF-IDF based ranking
    - Simple frequency-based scoring
    """
    
    def __init__(self, use_tfidf: bool = True):
        """
        Initialize the search engine.
        
        Args:
            use_tfidf: Whether to use TF-IDF ranking (True) or simple scoring (False)
        """
        self.tokenizer = Tokenizer(remove_stop_words=True, min_length=2)
        self.index = InvertedIndex()
        self.ranker = TFIDFRanker(self.index) if use_tfidf else None
        self.use_tfidf = use_tfidf
        self.doc_id_counter = 0
        self.filename_to_id: Dict[str, int] = {}
    
    def index_directory(self, directory: str) -> int:
        """
        Index all text and code files in a directory.
        
        Args:
            directory: Path to directory containing text/code files
            
        Returns:
            Number of documents indexed
        """
        count = 0
        directory_path = Path(directory)
        
        if not directory_path.exists():
            print(f"Error: Directory '{directory}' does not exist")
            return 0
        
        # Support multiple file extensions
        supported_extensions = ['*.txt', '*.py', '*.c', '*.cpp', '*.java', '*.js', '*.h', '*.hpp', '*.cs', '*.go', '*.rb', '*.php']
        
        # Search recursively in all subdirectories using **/ pattern
        for pattern in supported_extensions:
            for file_path in directory_path.rglob(pattern):
                if self.index_file(str(file_path)):
                    count += 1
        
        return count
    
    def index_file(self, file_path: str) -> bool:
        """
        Index a single text file.
        
        Args:
            file_path: Path to text file to index
            
        Returns:
            True if successful, False otherwise
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            return self.index_content(content, file_path)
        
        except FileNotFoundError:
            print(f"Error: File '{file_path}' not found")
            return False
        except Exception as e:
            print(f"Error indexing file '{file_path}': {str(e)}")
            return False
    
    def index_content(self, content: str, source_name: str = None) -> bool:
        """
        Index text content directly.
        
        Args:
            content: Text content to index
            source_name: Name/identifier for the content
            
        Returns:
            True if successful
        """
        if not content.strip():
            return False
        
        tokens = self.tokenizer.tokenize(content)
        if not tokens:
            return False
        
        self.doc_id_counter += 1
        doc_id = self.doc_id_counter
        
        if source_name:
            self.filename_to_id[source_name] = doc_id
        
        # Pass content to index for phrase search support
        self.index.add_document(doc_id, source_name or f"doc_{doc_id}", tokens, content)
        return True
    
    def search(self, query: str, top_k: int = 10) -> List[Dict]:
        """
        Search for documents matching the query.
        
        Args:
            query: Search query string
            top_k: Number of top results to return
            
        Returns:
            List of search results with metadata
        """
        if not query.strip():
            return []
        
        # Tokenize query
        query_terms = self.tokenizer.tokenize(query)
        
        if not query_terms:
            print("No valid terms in query")
            return []
        
        # Find documents containing ALL query terms (AND logic)
        candidate_docs = self.index.search(query_terms)
        
        if not candidate_docs:
            return []
        
        # Rank documents
        if self.use_tfidf and self.ranker:
            ranked_docs = self.ranker.rank_documents(
                query_terms, 
                list(candidate_docs), 
                top_k=top_k
            )
        else:
            ranked_docs = self.ranker.simple_score(
                query_terms, 
                list(candidate_docs), 
                top_k=top_k
            ) if self.ranker else [(doc_id, 0) for doc_id in list(candidate_docs)[:top_k]]
        
        # Format results
        results = []
        for doc_id, score in ranked_docs:
            doc_info = self.index.get_document_info(doc_id)
            if doc_info:
                results.append({
                    'doc_id': doc_id,
                    'filename': doc_info[0],
                    'score': score,
                    'tokens': doc_info[2],
                    'query_terms': query_terms,
                    'term_scores': self._get_term_breakdown(query_terms, doc_id)
                })
        
        return results
    
    def _get_term_breakdown(self, query_terms: List[str], doc_id: int) -> Dict[str, float]:
        """Get TF-IDF scores for each query term in a document."""
        if self.use_tfidf and self.ranker:
            return self.ranker.get_tfidf_scores(query_terms, doc_id)
        else:
            return {term: self.index.get_term_frequency(term, doc_id) 
                   for term in query_terms}
    
    def get_statistics(self) -> Dict:
        """Get search engine statistics."""
        stats = self.index.statistics()
        stats['ranking_method'] = 'TF-IDF' if self.use_tfidf else 'Simple Frequency'
        return stats
    
    def print_index_stats(self):
        """Print index statistics to console."""
        stats = self.get_statistics()
        print("\n" + "="*50)
        print("SEARCH ENGINE STATISTICS")
        print("="*50)
        print(f"Total Documents Indexed: {stats['total_documents']}")
        print(f"Total Unique Terms: {stats['total_terms']}")
        print(f"Average Tokens per Document: {stats['average_terms_per_doc']:.2f}")
        print(f"Ranking Method: {stats['ranking_method']}")
        print("="*50 + "\n")
    
    def print_results(self, results: List[Dict], query: str):
        """Pretty print search results."""
        print(f"\n{'='*70}")
        print(f"Search Results for: '{query}'")
        print(f"Found: {len(results)} results")
        print("="*70)
        
        if not results:
            print("No results found.")
            return
        
        for i, result in enumerate(results, 1):
            print(f"\n{i}. {result['filename']}")
            print(f"   Score: {result['score']:.4f}")
            print(f"   Document Tokens: {result['tokens']}")
            
            if result['term_scores']:
                print(f"   Term Breakdown:")
                for term, score in result['term_scores'].items():
                    print(f"      - '{term}': {score:.4f}")
        
        print("\n" + "="*70 + "\n")
    
    def search_phrase(self, phrase: str) -> List[Dict]:
        """
        Search for an exact phrase/sentence in documents.
        Returns documents with line numbers where the phrase appears.
        
        Args:
            phrase: The exact phrase to search for
            
        Returns:
            List of results with exact matches and line numbers
        """
        if not phrase.strip():
            return []
        
        results = self.index.search_phrase(phrase)
        return results
    
    def search_smart(self, phrase: str, threshold: float = 0.3) -> Dict:
        """
        Smart search: tries exact phrase match first, then nearest matches.
        
        Args:
            phrase: The phrase/sentence to search for
            threshold: Minimum similarity score for nearest matches (0-1)
            
        Returns:
            Dictionary with search_type ('exact' or 'nearest') and results
        """
        if not phrase.strip():
            return {'search_type': 'empty', 'results': []}
        
        # Try exact phrase search first
        exact_results = self.index.search_phrase(phrase)
        
        if exact_results:
            return {
                'search_type': 'exact',
                'query': phrase,
                'results': exact_results
            }
        
        # If no exact match, try nearest match
        nearest_results = self.index.search_nearest(phrase, threshold)
        
        return {
            'search_type': 'nearest',
            'query': phrase,
            'results': nearest_results
        }
    
    def print_phrase_results(self, search_result: Dict):
        """
        Pretty print phrase/sentence search results with line numbers.
        
        Args:
            search_result: Result dictionary from search_smart()
        """
        search_type = search_result.get('search_type', 'unknown')
        query = search_result.get('query', '')
        results = search_result.get('results', [])
        
        print(f"\n{'='*70}")
        print(f"Phrase Search for: \"{query}\"")
        print(f"Search Type: {search_type.upper()}")
        print(f"Found in: {len(results)} document(s)")
        print("="*70)
        
        if not results:
            print("\nNo results found.")
            if search_type == 'nearest':
                print("Tip: Try lowering the similarity threshold or using different keywords.")
            return
        
        for doc_result in results:
            filename = doc_result['filename'].split('/')[-1]
            matches = doc_result['matches']
            
            print(f"\n📄 {filename}")
            
            if search_type == 'exact':
                print(f"   Found {len(matches)} exact match(es):")
            else:
                best_score = doc_result.get('best_score', 0)
                print(f"   Best match score: {best_score:.2%}")
            
            for match in matches[:5]:  # Show top 5 matches per document
                line_num = match['line_number']
                line_content = match['line_content']
                match_type = match.get('match_type', 'unknown')
                
                if match_type == 'exact':
                    print(f"   Line {line_num}: {line_content[:80]}{'...' if len(line_content) > 80 else ''}")
                else:
                    score = match.get('score', 0)
                    matched_words = match.get('matched_words', [])
                    print(f"   Line {line_num} ({score:.0%} match): {line_content[:70]}{'...' if len(line_content) > 70 else ''}")
                    if matched_words:
                        print(f"      Matched: {', '.join(matched_words[:5])}")
        
        print("\n" + "="*70 + "\n")

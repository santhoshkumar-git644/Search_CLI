"""
Inverted Index module for efficient document retrieval.
Maps terms to documents containing them (using hashmaps).
"""

from typing import Dict, List, Set
from collections import defaultdict
import math


class InvertedIndex:
    """
    Inverted index data structure for fast document retrieval.
    Uses hashmaps to store term -> document mappings.
    """
    
    def __init__(self):
        """Initialize the inverted index."""
        # term -> {doc_id: term_frequency}
        self.index: Dict[str, Dict[int, int]] = defaultdict(lambda: defaultdict(int))
        
        # Document storage: doc_id -> (filename, content, token_count)
        self.documents: Dict[int, tuple] = {}
        
        # Store original content for phrase search: doc_id -> content
        self.document_content: Dict[int, str] = {}
        
        # Store line mapping: doc_id -> list of lines
        self.document_lines: Dict[int, List[str]] = {}
        
        # Document frequency for each term
        self.doc_frequency: Dict[str, int] = defaultdict(int)
        
        # Total documents indexed
        self.total_docs = 0
    
    def add_document(self, doc_id: int, filename: str, tokens: List[str], content: str = None):
        """
        Add a document to the index.
        
        Args:
            doc_id: Unique document identifier
            filename: Name/path of the document
            tokens: List of tokens from the document
            content: Original document content (optional, for phrase search)
        """
        # Calculate term frequencies for this document
        term_freq = defaultdict(int)
        for token in tokens:
            term_freq[token] += 1
        
        # Store document metadata
        self.documents[doc_id] = (filename, content, len(tokens))
        
        # Store content and lines for phrase search
        if content:
            self.document_content[doc_id] = content
            self.document_lines[doc_id] = content.split('\n')
        
        # Update index and document frequency
        for term, freq in term_freq.items():
            self.index[term][doc_id] = freq
            # Only count unique documents per term
            if len(self.index[term]) == 1:  # First time seeing this term
                self.doc_frequency[term] = 1
            else:
                self.doc_frequency[term] = len(self.index[term])
        
        self.total_docs += 1
    
    def search(self, terms: List[str]) -> Set[int]:
        """
        Search for documents containing all terms.
        
        Args:
            terms: List of search terms
            
        Returns:
            Set of document IDs matching all terms
        """
        if not terms:
            return set()
        
        # Start with documents containing the first term
        result = set(self.index.get(terms[0], {}).keys())
        
        # Intersect with documents containing other terms
        for term in terms[1:]:
            result &= set(self.index.get(term, {}).keys())
        
        return result
    
    def search_any(self, terms: List[str]) -> Set[int]:
        """
        Search for documents containing any of the terms.
        
        Args:
            terms: List of search terms
            
        Returns:
            Set of document IDs matching any term
        """
        result = set()
        for term in terms:
            result |= set(self.index.get(term, {}).keys())
        return result
    
    def get_term_frequency(self, term: str, doc_id: int) -> int:
        """
        Get term frequency in a specific document.
        
        Args:
            term: The term to look up
            doc_id: The document ID
            
        Returns:
            Term frequency (0 if not found)
        """
        return self.index.get(term, {}).get(doc_id, 0)
    
    def get_document_frequency(self, term: str) -> int:
        """
        Get the number of documents containing a term.
        
        Args:
            term: The term to look up
            
        Returns:
            Number of documents containing the term
        """
        return len(self.index.get(term, {}))
    
    def get_all_terms(self) -> Set[str]:
        """Get all indexed terms."""
        return set(self.index.keys())
    
    def get_document_info(self, doc_id: int) -> tuple:
        """
        Get document metadata.
        
        Args:
            doc_id: The document ID
            
        Returns:
            Tuple of (filename, content, token_count)
        """
        return self.documents.get(doc_id, None)
    
    def get_posting_list(self, term: str) -> Dict[int, int]:
        """
        Get the posting list for a term (doc_id -> term_frequency).
        
        Args:
            term: The term to look up
            
        Returns:
            Dictionary of document IDs to term frequencies
        """
        return dict(self.index.get(term, {}))
    
    def search_phrase(self, phrase: str) -> List[Dict]:
        """
        Search for an exact phrase/sentence in documents.
        
        Args:
            phrase: The exact phrase to search for
            
        Returns:
            List of dictionaries containing doc_id, filename, line_numbers, and matched_lines
        """
        results = []
        phrase_lower = phrase.lower()
        
        for doc_id, content in self.document_content.items():
            matches = []
            lines = self.document_lines[doc_id]
            
            # Search for exact phrase in each line
            for line_num, line in enumerate(lines, 1):
                if phrase_lower in line.lower():
                    matches.append({
                        'line_number': line_num,
                        'line_content': line.strip(),
                        'match_type': 'exact'
                    })
            
            if matches:
                filename, _, _ = self.documents[doc_id]
                results.append({
                    'doc_id': doc_id,
                    'filename': filename,
                    'matches': matches,
                    'total_matches': len(matches)
                })
        
        return results
    
    def search_nearest(self, phrase: str, threshold: float = 0.5) -> List[Dict]:
        """
        Search for nearest matches when exact phrase is not found.
        Uses word overlap scoring.
        
        Args:
            phrase: The phrase to search for
            threshold: Minimum match score (0-1) to include in results
            
        Returns:
            List of dictionaries with doc_id, filename, line_numbers, scores, and matched_lines
        """
        from tokenizer import Tokenizer
        tokenizer = Tokenizer(remove_stop_words=False, min_length=1)
        phrase_tokens = set(tokenizer.tokenize(phrase))
        
        if not phrase_tokens:
            return []
        
        results = []
        
        for doc_id, content in self.document_content.items():
            lines = self.document_lines[doc_id]
            line_matches = []
            
            for line_num, line in enumerate(lines, 1):
                line_tokens = set(tokenizer.tokenize(line))
                
                if line_tokens:
                    # Calculate overlap score
                    overlap = len(phrase_tokens & line_tokens)
                    score = overlap / len(phrase_tokens)
                    
                    if score >= threshold:
                        line_matches.append({
                            'line_number': line_num,
                            'line_content': line.strip(),
                            'score': score,
                            'match_type': 'nearest',
                            'matched_words': list(phrase_tokens & line_tokens)
                        })
            
            if line_matches:
                # Sort by score descending
                line_matches.sort(key=lambda x: x['score'], reverse=True)
                filename, _, _ = self.documents[doc_id]
                
                results.append({
                    'doc_id': doc_id,
                    'filename': filename,
                    'matches': line_matches[:5],  # Top 5 matches per document
                    'best_score': line_matches[0]['score']
                })
        
        # Sort results by best score
        results.sort(key=lambda x: x['best_score'], reverse=True)
        return results
    
    def statistics(self) -> Dict:
        """Get index statistics."""
        return {
            'total_documents': self.total_docs,
            'total_terms': len(self.index),
            'average_terms_per_doc': sum(token_count for _, _, token_count in self.documents.values()) / self.total_docs if self.total_docs > 0 else 0,
        }

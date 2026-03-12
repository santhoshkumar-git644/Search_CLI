"""
TF-IDF ranking module for scoring search results.
Implements Term Frequency-Inverse Document Frequency scoring.
"""

import math
from typing import List, Dict, Tuple
from inverted_index import InvertedIndex


class TFIDFRanker:
    """
    TF-IDF based ranking system for search results.
    Scores documents based on term importance using TF-IDF algorithm.
    """
    
    def __init__(self, index: InvertedIndex, use_log_tf: bool = True):
        """
        Initialize TF-IDF ranker.
        
        Args:
            index: InvertedIndex instance to rank
            use_log_tf: Whether to use log(1 + TF) instead of raw TF
        """
        self.index = index
        self.use_log_tf = use_log_tf
        self.idf_cache: Dict[str, float] = {}
        self._precompute_idf()
    
    def _precompute_idf(self):
        """Precompute IDF values for all terms."""
        for term in self.index.get_all_terms():
            self.idf_cache[term] = self._calculate_idf(term)
    
    def _calculate_idf(self, term: str) -> float:
        """
        Calculate Inverse Document Frequency for a term.
        
        IDF = log(total_docs / docs_with_term)
        
        Args:
            term: The term to calculate IDF for
            
        Returns:
            IDF value
        """
        if term in self.idf_cache:
            return self.idf_cache[term]
        
        doc_freq = self.index.get_document_frequency(term)
        if doc_freq == 0:
            return 0.0
        
        idf = math.log(self.index.total_docs / doc_freq)
        return idf
    
    def _calculate_tf(self, term: str, doc_id: int) -> float:
        """
        Calculate Term Frequency for a term in a document.
        
        TF = count of term / total terms in document (normalized)
        Or: log(1 + count) if use_log_tf is True
        
        Args:
            term: The term
            doc_id: The document ID
            
        Returns:
            TF value
        """
        term_count = self.index.get_term_frequency(term, doc_id)
        if term_count == 0:
            return 0.0
        
        if self.use_log_tf:
            return math.log(1 + term_count)
        
        # Get total term count in document
        doc_info = self.index.get_document_info(doc_id)
        if doc_info:
            total_terms = doc_info[2]
            return term_count / total_terms if total_terms > 0 else 0
        
        return term_count
    
    def _calculate_tfidf(self, term: str, doc_id: int) -> float:
        """
        Calculate TF-IDF score for a term in a document.
        
        TF-IDF = TF(term, doc) * IDF(term)
        
        Args:
            term: The term
            doc_id: The document ID
            
        Returns:
            TF-IDF score
        """
        tf = self._calculate_tf(term, doc_id)
        idf = self.idf_cache.get(term, 0.0)
        return tf * idf
    
    def rank_documents(self, query_terms: List[str], 
                       doc_ids: List[int], 
                       top_k: int = None) -> List[Tuple[int, float]]:
        """
        Rank documents based on TF-IDF scores for query terms.
        
        Args:
            query_terms: List of query terms
            doc_ids: List of document IDs to rank
            top_k: Return only top K results (None for all)
            
        Returns:
            List of (doc_id, score) tuples sorted by score (descending)
        """
        if not query_terms or not doc_ids:
            return []
        
        scores = {}
        
        # Calculate TF-IDF score for each document
        for doc_id in doc_ids:
            score = 0.0
            for term in query_terms:
                score += self._calculate_tfidf(term, doc_id)
            scores[doc_id] = score
        
        # Sort by score descending
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        if top_k:
            ranked = ranked[:top_k]
        
        return ranked
    
    def get_tfidf_scores(self, query_terms: List[str], 
                        doc_id: int) -> Dict[str, float]:
        """
        Get individual TF-IDF scores for each query term in a document.
        
        Args:
            query_terms: List of query terms
            doc_id: The document ID
            
        Returns:
            Dictionary mapping term -> TF-IDF score
        """
        scores = {}
        for term in query_terms:
            scores[term] = self._calculate_tfidf(term, doc_id)
        return scores
    
    def simple_score(self, query_terms: List[str], 
                     doc_ids: List[int], 
                     top_k: int = None) -> List[Tuple[int, float]]:
        """
        Simple scoring: sum of term frequencies (no IDF).
        
        Args:
            query_terms: List of query terms
            doc_ids: List of document IDs to rank
            top_k: Return only top K results (None for all)
            
        Returns:
            List of (doc_id, score) tuples sorted by score (descending)
        """
        scores = {}
        
        for doc_id in doc_ids:
            score = sum(self.index.get_term_frequency(term, doc_id) 
                       for term in query_terms)
            scores[doc_id] = score
        
        ranked = sorted(scores.items(), key=lambda x: x[1], reverse=True)
        
        if top_k:
            ranked = ranked[:top_k]
        
        return ranked

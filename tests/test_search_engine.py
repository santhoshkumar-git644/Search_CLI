"""
Unit tests for Mini Google Search Engine components.
"""

import sys
import os
import unittest

# Add src directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from tokenizer import Tokenizer
from inverted_index import InvertedIndex
from tfidf_ranker import TFIDFRanker
from search_engine import SearchEngine


class TestTokenizer(unittest.TestCase):
    """Test cases for the Tokenizer class."""
    
    def setUp(self):
        self.tokenizer = Tokenizer(remove_stop_words=True)
    
    def test_basic_tokenization(self):
        """Test basic text tokenization."""
        tokens = self.tokenizer.tokenize("Hello world from Python!")
        self.assertIn("hello", tokens)
        self.assertIn("world", tokens)
        self.assertIn("python", tokens)
    
    def test_stop_words_removal(self):
        """Test that stop words are removed."""
        tokens = self.tokenizer.tokenize("The quick brown fox")
        self.assertNotIn("the", tokens)
        self.assertIn("quick", tokens)
        self.assertIn("brown", tokens)
    
    def test_lowercase_conversion(self):
        """Test that text is converted to lowercase."""
        tokens = self.tokenizer.tokenize("HELLO WORLD")
        self.assertIn("hello", tokens)
        self.assertIn("world", tokens)
    
    def test_punctuation_removal(self):
        """Test that punctuation is removed."""
        tokens = self.tokenizer.tokenize("Hello, world! How are you?")
        for token in tokens:
            self.assertTrue(token.isalpha())
    
    def test_empty_string(self):
        """Test tokenization of empty string."""
        tokens = self.tokenizer.tokenize("")
        self.assertEqual(tokens, [])
    
    def test_min_length_filter(self):
        """Test minimum length filtering."""
        tokenizer = Tokenizer(remove_stop_words=False, min_length=3)
        tokens = tokenizer.tokenize("a big cat and dog")
        self.assertNotIn("a", tokens)
        self.assertIn("big", tokens)


class TestInvertedIndex(unittest.TestCase):
    """Test cases for the InvertedIndex class."""
    
    def setUp(self):
        self.index = InvertedIndex()
        self.index.add_document(1, "doc1.txt", ["python", "programming", "language"])
        self.index.add_document(2, "doc2.txt", ["python", "web", "development"])
        self.index.add_document(3, "doc3.txt", ["java", "programming", "language"])
    
    def test_add_document(self):
        """Test adding documents to index."""
        self.assertEqual(self.index.total_docs, 3)
    
    def test_search_all_terms(self):
        """Test searching for documents with all terms."""
        results = self.index.search(["python", "programming"])
        self.assertEqual(len(results), 1)  # doc1 has both
    
    def test_search_any_term(self):
        """Test searching for documents with any term."""
        results = self.index.search_any(["python"])
        self.assertEqual(len(results), 2)
    
    def test_term_frequency(self):
        """Test getting term frequency."""
        freq = self.index.get_term_frequency("python", 1)
        self.assertEqual(freq, 1)
    
    def test_document_frequency(self):
        """Test getting document frequency."""
        doc_freq = self.index.get_document_frequency("programming")
        self.assertEqual(doc_freq, 2)
    
    def test_get_all_terms(self):
        """Test retrieving all indexed terms."""
        terms = self.index.get_all_terms()
        expected = {"python", "programming", "language", "web", "development", "java"}
        self.assertEqual(terms, expected)


class TestTFIDFRanker(unittest.TestCase):
    """Test cases for the TFIDFRanker class."""
    
    def setUp(self):
        self.index = InvertedIndex()
        self.index.add_document(1, "doc1.txt", ["python", "programming", "python"])
        self.index.add_document(2, "doc2.txt", ["java", "programming", "java", "java"])
        self.ranker = TFIDFRanker(self.index)
    
    def test_idf_calculation(self):
        """Test IDF calculation."""
        # Both docs have "programming", so IDF should be log(2/2) = log(1) = 0
        idf = self.ranker._calculate_idf("programming")
        self.assertEqual(idf, 0.0)
    
    def test_tf_calculation(self):
        """Test TF calculation."""
        tf = self.ranker._calculate_tf("python", 1)
        self.assertGreater(tf, 0)
    
    def test_ranking(self):
        """Test document ranking."""
        ranked = self.ranker.rank_documents(["python"], [1, 2])
        # Doc 1 has python, doc 2 doesn't
        self.assertEqual(ranked[0][0], 1)
    
    def test_simple_score(self):
        """Test simple frequency-based scoring."""
        ranked = self.ranker.simple_score(["java"], [1, 2])
        # Doc 2 has more java occurrences
        self.assertEqual(ranked[0][0], 2)


class TestSearchEngine(unittest.TestCase):
    """Test cases for the SearchEngine class."""
    
    def setUp(self):
        self.engine = SearchEngine(use_tfidf=True)
        self.engine.index_content("Python is a programming language", "doc1")
        self.engine.index_content("Java is also a programming language", "doc2")
        self.engine.index_content("Web development with Python and JavaScript", "doc3")
    
    def test_indexing(self):
        """Test content indexing."""
        stats = self.engine.get_statistics()
        self.assertEqual(stats['total_documents'], 3)
    
    def test_search_results(self):
        """Test search functionality."""
        results = self.engine.search("Python programming")
        self.assertGreater(len(results), 0)
    
    def test_empty_search(self):
        """Test search with empty query."""
        results = self.engine.search("")
        self.assertEqual(len(results), 0)
    
    def test_no_results_search(self):
        """Test search with no matching documents."""
        results = self.engine.search("xyz123abc")
        self.assertEqual(len(results), 0)
    
    def test_ranking_order(self):
        """Test that results are ranked by score."""
        results = self.engine.search("Python")
        if len(results) > 1:
            # Check that scores are in descending order
            for i in range(len(results) - 1):
                self.assertGreaterEqual(results[i]['score'], results[i+1]['score'])


if __name__ == '__main__':
    unittest.main()

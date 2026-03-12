"""
Tokenizer module for text preprocessing and tokenization.
Handles lowercasing, punctuation removal, and stop word filtering.
"""

import re
import string
from typing import List, Set


class Tokenizer:
    """Tokenizes text into words for indexing and searching."""
    
    # Common English stop words
    STOP_WORDS: Set[str] = {
        'a', 'about', 'after', 'again', 'all', 'am', 'an', 'and', 'any', 'are',
        'as', 'at', 'be', 'because', 'been', 'before', 'being', 'below', 'both',
        'but', 'by', 'can', 'could', 'did', 'do', 'does', 'doing', 'don', 'down',
        'during', 'each', 'few', 'for', 'from', 'further', 'had', 'has', 'have',
        'having', 'he', 'her', 'here', 'hers', 'herself', 'him', 'himself', 'his',
        'how', 'i', 'if', 'in', 'into', 'is', 'it', 'its', 'itself', 'just', 'me',
        'might', 'more', 'most', 'my', 'myself', 'no', 'nor', 'not', 'of', 'off',
        'on', 'only', 'or', 'other', 'our', 'ours', 'ourselves', 'out', 'over',
        'own', 'same', 'she', 'should', 'so', 'some', 'such', 'than', 'that',
        'the', 'their', 'theirs', 'them', 'themselves', 'then', 'there', 'these',
        'they', 'this', 'those', 'to', 'too', 'under', 'until', 'up', 'very',
        'was', 'we', 'were', 'what', 'when', 'where', 'which', 'while', 'who',
        'whom', 'why', 'will', 'with', 'you', 'your', 'yours', 'yourself', 'yourselves'
    }
    
    def __init__(self, remove_stop_words: bool = True, min_length: int = 1):
        """
        Initialize tokenizer.
        
        Args:
            remove_stop_words: Whether to filter out common stop words
            min_length: Minimum token length to include
        """
        self.remove_stop_words = remove_stop_words
        self.min_length = min_length
    
    def tokenize(self, text: str) -> List[str]:
        """
        Tokenize text into a list of words.
        
        Args:
            text: Input text to tokenize
            
        Returns:
            List of tokens after preprocessing
        """
        if not text:
            return []
        
        # Convert to lowercase
        text = text.lower()
        
        # Remove punctuation and extra whitespace
        text = re.sub(f'[{re.escape(string.punctuation)}]', ' ', text)
        
        # Split on whitespace and filter
        tokens = text.split()
        
        # Filter based on criteria
        tokens = [
            token for token in tokens
            if len(token) >= self.min_length
            and not (self.remove_stop_words and token in self.STOP_WORDS)
            and token.isalpha()  # Only alphabetic tokens
        ]
        
        return tokens
    
    def tokenize_with_positions(self, text: str) -> List[tuple]:
        """
        Tokenize text and return tokens with their positions.
        
        Args:
            text: Input text to tokenize
            
        Returns:
            List of (token, position) tuples
        """
        if not text:
            return []
        
        original_text = text.lower()
        tokens = self.tokenize(text)
        positions = []
        current_pos = 0
        
        for token in tokens:
            pos = original_text.find(token, current_pos)
            if pos != -1:
                positions.append((token, pos))
                current_pos = pos + len(token)
        
        return positions

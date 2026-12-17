# test_tokennftstaking.py
"""
Tests for TokenNFTStaking module.
"""

import unittest
from tokennftstaking import TokenNFTStaking

class TestTokenNFTStaking(unittest.TestCase):
    """Test cases for TokenNFTStaking class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = TokenNFTStaking()
        self.assertIsInstance(instance, TokenNFTStaking)
        
    def test_run_method(self):
        """Test the run method."""
        instance = TokenNFTStaking()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_ainftyield.py
"""
Tests for AINFTYield module.
"""

import unittest
from ainftyield import AINFTYield

class TestAINFTYield(unittest.TestCase):
    """Test cases for AINFTYield class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTYield()
        self.assertIsInstance(instance, AINFTYield)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTYield()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

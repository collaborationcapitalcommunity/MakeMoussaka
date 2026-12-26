# test_makemoussaka.py
"""
Tests for MakeMoussaka module.
"""

import unittest
from makemoussaka import MakeMoussaka

class TestMakeMoussaka(unittest.TestCase):
    """Test cases for MakeMoussaka class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MakeMoussaka()
        self.assertIsInstance(instance, MakeMoussaka)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MakeMoussaka()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

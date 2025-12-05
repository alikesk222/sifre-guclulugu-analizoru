"""
Şifre Analizörü Unit Testleri
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import unittest
from src.analyzer import PasswordAnalyzer
from src.crack_time import CrackTimeCalculator
from src.common_passwords import is_common_password


class TestPasswordAnalyzer(unittest.TestCase):
    """PasswordAnalyzer sınıfı testleri."""
    
    def setUp(self):
        self.analyzer = PasswordAnalyzer()
    
    def test_empty_password(self):
        result = self.analyzer.analyze("")
        self.assertEqual(result.score, 0)
        self.assertEqual(result.strength, "Yok")
    
    def test_weak_password(self):
        result = self.analyzer.analyze("123456")
        self.assertLess(result.score, 30)
        self.assertTrue(result.is_common)
    
    def test_medium_password(self):
        result = self.analyzer.analyze("Password1")
        self.assertGreater(result.score, 20)
        self.assertTrue(result.has_uppercase)
        self.assertTrue(result.has_lowercase)
        self.assertTrue(result.has_digits)
    
    def test_strong_password(self):
        result = self.analyzer.analyze("MyS3cur3P@ssw0rd!")
        self.assertGreater(result.score, 60)
        self.assertTrue(result.has_special)
    
    def test_character_detection(self):
        result = self.analyzer.analyze("aA1!")
        self.assertTrue(result.has_lowercase)
        self.assertTrue(result.has_uppercase)
        self.assertTrue(result.has_digits)
        self.assertTrue(result.has_special)
    
    def test_sequential_detection(self):
        result = self.analyzer.analyze("abc123xyz")
        self.assertTrue(result.has_sequential)
    
    def test_repeated_detection(self):
        result = self.analyzer.analyze("paaa111word")
        self.assertTrue(result.has_repeated)


class TestCrackTimeCalculator(unittest.TestCase):
    """CrackTimeCalculator sınıfı testleri."""
    
    def setUp(self):
        self.calc = CrackTimeCalculator()
    
    def test_empty_password(self):
        result = self.calc.calculate("")
        self.assertEqual(result.total_combinations, 0)
    
    def test_simple_password(self):
        result = self.calc.calculate("abc")
        self.assertGreater(result.total_combinations, 0)
    
    def test_complex_password(self):
        result = self.calc.calculate("MyP@ssw0rd123!")
        self.assertGreater(result.entropy_bits, 50)


class TestCommonPasswords(unittest.TestCase):
    """Yaygın şifre kontrolü testleri."""
    
    def test_common_password(self):
        self.assertTrue(is_common_password("123456"))
        self.assertTrue(is_common_password("password"))
        self.assertTrue(is_common_password("qwerty"))
    
    def test_uncommon_password(self):
        self.assertFalse(is_common_password("xK9#mP2$vL"))


if __name__ == "__main__":
    unittest.main()

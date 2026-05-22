# ============================================================
# Advanced Translation Suite — Linguify AI
# ============================================================

import sys
import unittest
from translator import translate_text, detect_language, LANGUAGES

class TestLinguifyCore(unittest.TestCase):
    
    def test_basic_translation(self):
        """Verify standard translations translate correctly."""
        print("Running: test_basic_translation...")
        res = translate_text("Good morning", "en", "es")
        self.assertTrue(any(x in res.lower() for x in ["buenos", "buen", "dias", "días", "día"]), f"Expected Spanish translation, got: {res}")
        print("-> test_basic_translation: PASSED")

    def test_multiple_languages_detection(self):
        """Verify language auto-detector accurately identifies multiple languages."""
        print("Running: test_multiple_languages_detection...")
        
        # Test French
        self.assertEqual(detect_language("Bonjour tout le monde"), "French")
        
        # Test Spanish
        self.assertEqual(detect_language("Hola como estas tu"), "Spanish")
        
        # Test German
        self.assertEqual(detect_language("Guten Tag welt"), "German")
        
        print("-> test_multiple_languages_detection: PASSED")

    def test_invalid_language_codes(self):
        """Verify translation raises exceptions for invalid/unsupported language pairs gracefully."""
        print("Running: test_invalid_language_codes...")
        with self.assertRaises(Exception):
            translate_text("Hello", "invalid_src", "invalid_tgt")
        print("-> test_invalid_language_codes: PASSED")


if __name__ == "__main__":
    print("========================================")
    print("  Linguify Core Tests Validation        ")
    print("========================================\n")
    runner = unittest.TextTestRunner(verbosity=2)
    suite = unittest.TestLoader().loadTestsFromTestCase(TestLinguifyCore)
    result = runner.run(suite)
    sys.exit(0 if result.wasSuccessful() else 1)

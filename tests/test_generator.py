import unittest
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.generator import generate_password, generate_passphrase


class TestGeneratePassword(unittest.TestCase):

    def test_default_length(self):
        """Default password should be 20 characters."""
        pwd = generate_password()
        self.assertEqual(len(pwd), 20)

    def test_custom_length(self):
        """Custom length should be respected."""
        pwd = generate_password(length=32)
        self.assertEqual(len(pwd), 32)

    def test_has_uppercase(self):
        """Generated password must contain at least one uppercase letter."""
        pwd = generate_password()
        self.assertTrue(bool(re.search(r"[A-Z]", pwd)))

    def test_has_lowercase(self):
        """Generated password must contain at least one lowercase letter."""
        pwd = generate_password()
        self.assertTrue(bool(re.search(r"[a-z]", pwd)))

    def test_has_digit(self):
        """Generated password must contain at least one digit."""
        pwd = generate_password()
        self.assertTrue(bool(re.search(r"\d", pwd)))

    def test_has_special(self):
        """Generated password must contain at least one special character."""
        pwd = generate_password()
        self.assertTrue(bool(re.search(r"[^A-Za-z0-9]", pwd)))

    def test_passwords_are_unique(self):
        """Two generated passwords should (almost certainly) be different."""
        passwords = {generate_password() for _ in range(10)}
        self.assertGreater(len(passwords), 1)


class TestGeneratePassphrase(unittest.TestCase):

    def test_default_has_4_words(self):
        """Default passphrase should have 4 words + a number."""
        phrase = generate_passphrase()
        # Split on -, _, or .
        parts = re.split(r"[-_.]", phrase)
        # Last part is the number, so 4 words + 1 number = 5 parts
        self.assertEqual(len(parts), 5)

    def test_ends_with_4_digit_number(self):
        """Passphrase must end with a 4-digit number."""
        phrase = generate_passphrase()
        parts = re.split(r"[-_.]", phrase)
        number_part = parts[-1]
        self.assertTrue(number_part.isdigit())
        self.assertEqual(len(number_part), 4)

    def test_passphrases_are_unique(self):
        """Two passphrases should (almost certainly) be different."""
        phrases = {generate_passphrase() for _ in range(10)}
        self.assertGreater(len(phrases), 1)

    def test_minimum_length(self):
        """Passphrase should be reasonably long."""
        phrase = generate_passphrase()
        self.assertGreater(len(phrase), 15)


if __name__ == "__main__":
    unittest.main()
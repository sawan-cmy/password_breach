import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.hasher import shal_hash, split_hash

class testSHA1Hasher(unittest.TestCase):

    def test_sha1_hash(self):
       result = shal_hash("password")
       self.assertEqual(result, "5BAA61E4C9B93F3F0682250B6CF8331B7EE68FD8")

    def test_output_format(self):
        result = shal_hash("hello")
        self.assertEqual(result, result.upper())

    def test_output_is_40_chars(self):
        result = shal_hash("any password here")
        self.assertEqual(len(result), 40)

    def test_same_input_same_output(self):
        self.assertEqual(shal_hash("test"), shal_hash("test"))

    def test_different_input_different_output(self):
        self.assertNotEqual(shal_hash("hello"), shal_hash("Hello"))

    def test_empty_string(self):
        result = shal_hash("")
        self.assertEqual(len(result), 40)
    
class testSplitter(unittest.TestCase):

    def test_prefix_length(self):
        """Prefix should always be exactly 5 characters."""
        full = shal_hash("password")
        prefix, suffix = split_hash(full)
        self.assertEqual(len(prefix), 5)

    def test_suffix_length(self):
        """Suffix should always be exactly 35 characters."""
        full = shal_hash("password")
        prefix, suffix = split_hash(full)
        self.assertEqual(len(suffix), 35)

    def test_prefix_plus_suffix_equals_full(self):
        """Prefix + suffix should reconstruct the original full hash."""
        full = shal_hash("test123")
        prefix, suffix = split_hash(full)
        self.assertEqual(prefix + suffix, full)


if __name__ == "__main__":
    unittest.main()
import unittest
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.strength import analyse_strength, get_score_label, get_risk_level


class TestAnalyseStrength(unittest.TestCase):

    def test_very_weak_password(self):
        result = analyse_strength("abc")
        self.assertLess(result["score"], 40)

    def test_strong_password(self):
        """A long, mixed password should score high."""
        result = analyse_strength("Tr0ub4dor&3-Correct-Horse!")
        self.assertGreater(result["score"], 70)

    def test_common_password_fails_check(self):
        """'password' should fail the no_common check."""
        result = analyse_strength("password")
        passed, _ = result["checks"]["no_common"]
        self.assertFalse(passed)

    def test_short_password_fails_length(self):
        """'abc' should fail the length_8 check."""
        result = analyse_strength("abc")
        passed, _ = result["checks"]["length_8"]
        self.assertFalse(passed)

    def test_repeated_chars_fails_check(self):
        """'aaabbb' should fail the no_repeat check."""
        result = analyse_strength("aaabbb111")
        passed, _ = result["checks"]["no_repeat"]
        self.assertFalse(passed)

    def test_score_is_capped_at_100(self):
        """Score should never exceed 100."""
        result = analyse_strength("Tr0ub4dor&3-Correct-Horse-Battery-Staple!")
        self.assertLessEqual(result["score"], 100)

    def test_score_is_non_negative(self):
        """Score should never go below 0."""
        result = analyse_strength("")
        self.assertGreaterEqual(result["score"], 0)

    def test_special_chars_pass(self):
        """Password with ! should pass the special check."""
        result = analyse_strength("Hello!World")
        passed, _ = result["checks"]["special"]
        self.assertTrue(passed)

    def test_sequential_pattern_fails(self):
        """'abc123' should fail the no_sequence check."""
        result = analyse_strength("Abc123!XYZ")
        passed, _ = result["checks"]["no_sequence"]
        self.assertFalse(passed)


class TestGetScoreLabel(unittest.TestCase):

    def test_strong_label(self):
        label, colour = get_score_label(85)
        self.assertEqual(label, "STRONG")
        self.assertEqual(colour, "green")

    def test_weak_label(self):
        label, colour = get_score_label(45)
        self.assertEqual(label, "WEAK")

    def test_very_weak_label(self):
        label, _ = get_score_label(20)
        self.assertEqual(label, "VERY WEAK")


class TestGetRiskLevel(unittest.TestCase):

    def test_critical_breach(self):
        label, colour, _ = get_risk_level(2_000_000, 80)
        self.assertEqual(label, "CRITICAL")

    def test_safe_not_breached_strong(self):
        label, colour, _ = get_risk_level(0, 85)
        self.assertEqual(label, "SAFE")
        self.assertEqual(colour, "green")

    def test_moderate_not_breached_weak(self):
        label, _, _ = get_risk_level(0, 30)
        self.assertEqual(label, "MODERATE")

    def test_unknown_when_api_unavailable(self):
        label, _, _ = get_risk_level(None, 80)
        self.assertEqual(label, "UNKNOWN")

    def test_high_when_api_unavailable_and_weak(self):
        label, _, _ = get_risk_level(None, 20)
        self.assertEqual(label, "HIGH")


if __name__ == "__main__":
    unittest.main()
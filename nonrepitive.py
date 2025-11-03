import unittest
from typing import Optional


def first_non_repeating_char(s: str) -> Optional[str]:
    """
    Returns the first non-repeating character in a string.
    Case-sensitive. Returns None if all characters repeat.
    """
    if not s:
        return None

    counts = {}
    # First pass: count each character
    for ch in s:
        counts[ch] = counts.get(ch, 0) + 1

    # Second pass: find the first with count 1
    for ch in s:
        if counts[ch] == 1:
            return ch

    return None


# -------------------- USER INPUT SECTION --------------------
if __name__ == "__main__":
    user_input = input("Enter a string: ").strip()
    result = first_non_repeating_char(user_input)

    if result:
        print(f"The first non-repeating character is: '{result}'")
    else:
        print("No non-repeating character found.")

    print("\nRunning internal tests...\n")

    # -------------------- TEST SECTION --------------------
    class TestFirstNonRepeatingChar(unittest.TestCase):
        def test_example(self):
            self.assertEqual(first_non_repeating_char("swiss"), "w")

        def test_empty_string(self):
            self.assertIsNone(first_non_repeating_char(""))

        def test_all_repeating(self):
            self.assertIsNone(first_non_repeating_char("aabbcc"))

        def test_single_char(self):
            self.assertEqual(first_non_repeating_char("z"), "z")

        def test_case_sensitive(self):
            # 'A' and 'a' are different characters, first non-repeating is 'A'
            self.assertEqual(first_non_repeating_char("aABa"), "A")


        def test_unicode_chars(self):
            self.assertEqual(first_non_repeating_char("ååç"), "ç")

        def test_first_is_non_repeating(self):
            # 'y' is the first non-repeating character in "xxyz"
            self.assertEqual(first_non_repeating_char("xxyz"), "y")

        def test_long_string(self):
            s = "a" * 1000 + "b" + "a" * 1000 + "c"
            self.assertEqual(first_non_repeating_char(s), "b")

    # Run tests (verbosity=2 gives clearer output)
    unittest.main(exit=False, verbosity=2)

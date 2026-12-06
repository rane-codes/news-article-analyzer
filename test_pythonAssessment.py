"""Unit tests for pythonAssessment.py  (run: python3 -m unittest -v)"""

import unittest

import pythonAssessment as pa


class TestCountSpecificWord(unittest.TestCase):
    def test_counts_whole_words_case_insensitive(self):
        self.assertEqual(pa.count_specific_word("Pie pie PIE pies other", "pie"), 3)

    def test_no_match_returns_zero(self):
        self.assertEqual(pa.count_specific_word("hello world", "pie"), 0)

    def test_empty_inputs(self):
        self.assertEqual(pa.count_specific_word("", "pie"), 0)
        self.assertEqual(pa.count_specific_word("some text", ""), 0)


class TestMostCommonWord(unittest.TestCase):
    def test_most_common(self):
        self.assertEqual(pa.identify_most_common_word("a b b c, b! a."), "b")

    def test_empty_returns_none(self):
        self.assertIsNone(pa.identify_most_common_word(""))


class TestAverageWordLength(unittest.TestCase):
    def test_average_ignores_punctuation(self):
        self.assertAlmostEqual(pa.calculate_average_word_length("ab, abcd!"), 3.0)

    def test_returns_float(self):
        self.assertIsInstance(pa.calculate_average_word_length("hi there"), float)

    def test_empty_returns_zero(self):
        self.assertEqual(pa.calculate_average_word_length(""), 0)


class TestCountParagraphs(unittest.TestCase):
    def test_paragraphs(self):
        self.assertEqual(pa.count_paragraphs("one\n\ntwo\n\n\nthree"), 3)

    def test_windows_line_endings(self):
        self.assertEqual(pa.count_paragraphs("one\r\n\r\ntwo"), 2)

    def test_empty_returns_one(self):
        self.assertEqual(pa.count_paragraphs(""), 1)


class TestCountSentences(unittest.TestCase):
    def test_sentences(self):
        self.assertEqual(pa.count_sentences("Hi. Is this it? Yes!"), 3)

    def test_abbreviations_do_not_split(self):
        self.assertEqual(pa.count_sentences("Dr. Clark works at ACME Inc. today."), 1)

    def test_no_terminal_punctuation(self):
        self.assertEqual(pa.count_sentences("just a heading"), 1)

    def test_empty_returns_one(self):
        self.assertEqual(pa.count_sentences(""), 1)


class TestWholeArticle(unittest.TestCase):
    def test_article_runs(self):
        text = pa.read_article(pa.find_article_path([]))
        self.assertEqual(pa.identify_most_common_word(text), "the")
        self.assertEqual(pa.count_paragraphs(text), 19)
        self.assertGreater(pa.count_sentences(text), 0)


if __name__ == "__main__":
    unittest.main()
"""pythonAssessment.py

Performs several text analysis tasks on a news article:

    1. Count how many times a specific word appears.
    2. Identify the most common word.
    3. Calculate the average word length.
    4. Count the paragraphs.
    5. Count the sentences.

Usage:
    python3 pythonAssessment.py                  # uses news_article.txt
    python3 pythonAssessment.py my_article.txt   # uses a file you name
"""

import os
import re
import sys
from collections import Counter

DEFAULT_ARTICLE = "news_article.txt"
DEFAULT_WORD = "pie"

# A word is a run of letters/digits, optionally joined by apostrophes
# (so "isn't" and "Master's" stay in one piece). Punctuation is excluded.
WORD_PATTERN = re.compile(r"[^\W_]+(?:['\u2019][^\W_]+)*")

# Sentence-ending punctuation (. ! ?), optionally followed by closing quotes
# or brackets, and then whitespace or the end of the text.
SENTENCE_END_PATTERN = re.compile(r"[.!?]+[\"'\u201d\u2019)\]]*(?=\s|$)")
CLOSING_MARKS = "\"'\u201d\u2019)]"

# Abbreviations whose trailing period does not end a sentence.
ABBREVIATIONS = {
    "mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs",
    "etc", "inc", "ltd", "co", "corp",
}


def count_specific_word(text, word):
    """Return how many times `word` appears in `text` (whole word, any case)."""
    word = word.strip()
    if not word:
        return 0
    pattern = r"(?<!\w)" + re.escape(word) + r"(?!\w)"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def identify_most_common_word(text):
    """Return the most common word in `text` (lowercase), or None if empty."""
    words = [w.lower().replace("\u2019", "'") for w in WORD_PATTERN.findall(text)]
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float, ignoring punctuation."""
    words = WORD_PATTERN.findall(text)
    if not words:
        return 0.0
    total_letters = 0
    for word in words:
        total_letters += len(re.sub(r"[\W_]", "", word))
    return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines)."""
    blocks = re.split(r"\n\s*\n", text.strip())
    paragraph_count = len([block for block in blocks if block.strip()])
    return max(paragraph_count, 1)


def _is_abbreviation(text, match):
    """Return True if the period in `match` belongs to an abbreviation."""
    if match.group().rstrip(CLOSING_MARKS) != ".":
        return False
    window = text[max(0, match.start() - 10):match.start()]
    previous_word = re.search(r"([^\W\d_]+)$", window)
    if previous_word is None:
        return False
    return previous_word.group(1).lower() in ABBREVIATIONS


def count_sentences(text):
    """Return the number of sentences, based on . ! and ? punctuation."""
    sentence_count = 0
    position = 0
    last_boundary = 0
    while position < len(text):
        match = SENTENCE_END_PATTERN.search(text, position)
        if match is None:
            break
        position = match.end()
        if not _is_abbreviation(text, match):
            sentence_count += 1
            last_boundary = position
    # Text left over after the last sentence end still counts as a sentence.
    if re.search(r"\w", text[last_boundary:]):
        sentence_count += 1
    return max(sentence_count, 1)


def read_article(path):
    """Read the whole article file into a single string."""
    with open(path, "r", encoding="utf-8-sig", errors="replace") as article_file:
        return article_file.read()


def find_article_path(args):
    """Locate the article: a path given on the command line, else a .txt file."""
    if args:
        return args[0] if os.path.isfile(args[0]) else None

    folders = [os.path.dirname(os.path.abspath(__file__)), os.getcwd()]
    for folder in folders:
        preferred = os.path.join(folder, DEFAULT_ARTICLE)
        if os.path.isfile(preferred):
            return preferred
    for folder in folders:
        for name in sorted(os.listdir(folder)):
            if name.lower().endswith(".txt") and name.lower() != "requirements.txt":
                return os.path.join(folder, name)
    return None


def prompt_for_word():
    """Ask which word to count; fall back to a default if nothing is entered."""
    try:
        entered = input(f"Enter a word to count (press Enter for '{DEFAULT_WORD}'): ")
    except EOFError:
        entered = ""
    if entered.strip():
        return entered.strip()
    else:
        print(f"No word entered, using '{DEFAULT_WORD}'.")
        return DEFAULT_WORD


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    path = find_article_path(args)
    if path is None:
        print(f"Error: could not find the article file. Put '{DEFAULT_ARTICLE}' "
              "next to this script or pass its path as an argument.")
        return 1

    article = read_article(path)
    print(f"Analyzing: {os.path.basename(path)}")
    print("=" * 40)

    word = prompt_for_word()
    occurrences = count_specific_word(article, word)
    label = "time" if occurrences == 1 else "times"
    print(f"1. The word '{word}' appears {occurrences} {label}.")

    most_common = identify_most_common_word(article)
    print(f"2. The most common word is: {most_common}")

    average_length = calculate_average_word_length(article)
    print(f"3. The average word length is: {average_length:.2f} characters")

    print(f"4. The number of paragraphs is: {count_paragraphs(article)}")
    print(f"5. The number of sentences is: {count_sentences(article)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
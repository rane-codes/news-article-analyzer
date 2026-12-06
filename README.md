# News Article Analyzer

`pythonAssessment.py` runs five text analysis tasks on a news article:

| Function | What it does | Empty-string result |
|---|---|---|
| `count_specific_word(text, word)` | Counts whole-word, case-insensitive matches | `0` |
| `identify_most_common_word(text)` | Most frequent word (lowercase) | `None` |
| `calculate_average_word_length(text)` | Mean word length, punctuation excluded | `0` |
| `count_paragraphs(text)` | Blocks separated by empty lines | `1` |
| `count_sentences(text)` | Sentences ending in `.` `!` `?` | `1` |

## Run

```bash
python3 pythonAssessment.py                 # uses news_article.txt
python3 pythonAssessment.py other_file.txt  # uses another article
```

The script asks which word to count (press Enter to use `pie`).

## Test

```bash
python3 -m unittest -v
```

Requires Python 3.8+ and no third-party packages.
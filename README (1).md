# News Article Text Analysis

A Python script that performs basic text analysis on a news article. It was built for the Summative Lab: *Analyse a News Article*, using the "ACME Inc. Unveils Revolutionary Apple Pie Machine" article as its input.

## Features

| Function | Description | Edge case |
|---|---|---|
| `count_specific_word(text, search_word)` | Counts how many times a word appears (case-insensitive, whole words only) | Returns `0` if there are no matches |
| `identify_most_common_word(text)` | Returns the most frequently used word | Returns `None` for an empty string |
| `calculate_average_word_length(text)` | Returns the average word length as a float, ignoring punctuation and special characters | Returns `0` for an empty string |
| `count_paragraphs(text)` | Counts blocks of text separated by empty lines | Returns `1` for an empty string |
| `count_sentences(text)` | Counts sentences ended by `.`, `!` or `?` | Returns `1` for an empty string |

A helper, `extract_words(text)`, lowercases the text and strips punctuation so the word-based functions share the same logic.

## Requirements

- Python 3.6 or newer
- No third-party packages (uses only the standard library: `re` and `collections`)

## Usage

1. Clone or download this repository.
2. Run the script from the project folder:

   ```bash
   python pythonAssessment.py
   ```

3. Enter a word to count when prompted, or press Enter to use the default word, `apple`.

### Example output

```
=== News Article Text Analysis ===

Enter a word to count (press Enter for 'apple'): 

Occurrences of 'apple': 16
Most common word: the
Average word length: 5.26
Number of paragraphs: 19
Number of sentences: 37
```

### Using the functions in your own code

```python
from pythonAssessment import count_specific_word, count_sentences

text = "Apples are tasty. Do you like apples? I do!"
print(count_specific_word(text, "apples"))  # 2
print(count_sentences(text))                # 3
```

## Design notes

- **Words:** Made of letters and digits, with an optional internal apostrophe (e.g. `isn't`). Curly apostrophes are treated as straight ones, and apostrophes are not counted toward word length.
- **Paragraphs:** Defined by empty lines, as the lab specifies. In this article the title and the five section headings each sit in their own block, so they are counted too (19 blocks in total: 6 headings and 13 body paragraphs).
- **Sentences:** Abbreviations such as `Dr.`, `Mr.`, `Inc.` and `Co.` do not end a sentence, and a sentence that closes with a quotation mark is still counted once. If you analyse text with other abbreviations, add them to the `ABBREVIATIONS` tuple.
- **Article text:** The article is stored in the `ARTICLE` constant so the script runs on its own. To analyse a different text, replace that string or pass your own string to any of the functions.

## Testing

The script was run against the article and checked with edge cases:

```python
from pythonAssessment import *

count_specific_word("a b c", "z")   # 0
identify_most_common_word("")       # None
calculate_average_word_length("")    # 0
count_paragraphs("")                 # 1
count_sentences("")                  # 1
count_sentences('Hi there. Dr. Smith said "go!" Really?')  # 3
count_paragraphs("a\n\nb\n\nc")      # 3
```

## Project files

```
.
├── pythonAssessment.py   # The analysis script
└── README.md             # This file
```

## Version control

Track changes with Git:

```bash
git init
git add pythonAssessment.py README.md
git commit -m "Add news article text analysis script and README"
```

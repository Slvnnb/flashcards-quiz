# Japanese Flashcards

A terminal flashcard app to learn Japanese vocabulary, written in Python.

Each card holds a word in kanji, its hiragana reading and its meaning. The app remembers which words you get wrong and shows them more often, so your reviews focus on what you don't know yet.

## Features

- **Review by level**: cards are sorted by JLPT level, from N5 (beginner) to N1 (expert).
- **Smart draw**: each word is drawn with a weight of `errors + 1`, so missed words come back more often. A word never appears twice in the same session.
- **Progress saved**: mistakes are stored in a JSON file and kept between sessions.
- **Add your own cards**: create new cards from the menu. Duplicates are refused, and you can stop at any time by leaving the kanji empty.
- **Safe inputs**: invalid numbers, unknown levels and empty levels are handled without crashing.

## Demo

```
========== Japanese Flashcards Quiz ==========
1) Review your current cards
2) Add new cards
3) Quit
What do you want to do ? 1
['N5', 'N4', 'N3', 'N2', 'N1']
Which difficulty do you want to review: n5
How many cards do you want to review ? 3
What does 猫 (ねこ) mean? chat
Very good!
What does 水 (みず) mean? feu
Failed, it was: Eau
What does 山 (やま) mean? montagne
Very good!
Final score: 2/3
```

## Getting started

Requirements: Python 3.8 or later. No external library is needed.

```bash
git clone <repository-url>
cd <repository-folder>
python main.py
```

On Windows, run the app from a terminal that supports UTF-8 so that kanji display correctly.

## Project structure

| File | Role |
|---|---|
| `main.py` | Main menu |
| `Quizz.py` | Review session: asks the questions and keeps the score |
| `Cards.py` | Weighted card draw and card creation |
| `inputs.py` | User input helpers (numbers, levels) and level checks |
| `json_handler.py` | Loading and saving the JSON file |
| `japanese_words.json` | The cards, sorted by level |

## Data format

```json
{
  "Japanese_Words": {
    "N5": {
      "chat": {
        "Kanji": "猫",
        "Hiragana": "ねこ",
        "Traduction": "Chat",
        "Sens": "L'animal",
        "Error": 0
      }
    }
  }
}
```

## How the draw works

1. Every card in the chosen level gets a weight equal to its number of errors plus one, so even a word you never missed can still appear.
2. One card is drawn with `random.choices`, using these weights.
3. The drawn card and its weight are removed from the lists, so the same card cannot be drawn again.
4. Steps 2 and 3 repeat until the requested number of cards is reached, or until the level runs out of cards.

## What I learned

- Reading and writing JSON, and keeping data between sessions
- Splitting a program into modules with one role each, and refactoring repeated code into functions
- Writing a weighted random draw without replacement
- Handling invalid inputs with `try` / `except`
- Using Git and GitHub with regular commits

## Roadmap

- [ ] Spaced repetition: show a word again after 1, 3, then 7 days
- [ ] Statistics: most missed words and average score
- [ ] Accept answers without accents (`ecole` for `école`)
- [ ] Nicer terminal display with Rich
- [ ] Web version with Streamlit

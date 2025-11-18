# Wordle

A **command-line implementation** of the game **Wordle**, written in Python using **Object-Oriented Programming (OOP)** and **Test-Driven Development (TDD)**. This game supports custom word length and colored terminal output.

## Table of Contents

- [Features](#features)
- [How To Play](#how-to-play)
- [Command-Line Options](#command-line-options)
- [The Plan](#the-plan)
- [File Structure](#file-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Testing](#testing)
- [References](#references)
- [License](#license)

## Features

- Fully playable **Wordle-style** game in the terminal
- Supports **custom word length** (default: 5)
- **Colored output** (green/yellow/red) via `colorama`
- **Pseudo-random word selection** from a file (or API)
- Clean **OOP structure** (`Word`, `Board`, `Renderer`, `Game`)
- Developed using **TDD** with `pytest`

## How To Play

You have **n + 1 attempts** to guess an **n-letter** target word.

Each letter in your guess is colored according to:

| Color         | Meaning                           |
| ------------- | --------------------------------- |
| **Green**     | Correct letter, correct position  |
| **Yellow**    | Correct letter, wrong position    |
| **Red**       | Letter not in the word            |

The default word length is **5**, but you can choose any length (`> 2`) using the `-n` flag.

## Command-Line Options

```bash
options:
  -h, --help           Show this help message and exit
  -n, --number NUMBER  Number of letters in a word.   
```

## The Plan

This is the plan I followed to develop this program.

0. Set up main classes:

    - [x] `Board` (Model): Store program's state
        - Properties:
            - Instance variables:
                - `height`
                - `width`
                - `words`
                - `choice` (load from file or API)
                - `filename`
                - `word_len`
                - `seed`
            - Class variables:
                - `status` - status points of a guess (EXACT == right letter, right place; CLOSE == right letter, wrong place; WRONG == wrong letter)
                - `FROM_FILE`, `FROM_API`
        - Methods:
            - `load()`
            - `matrix()` -> 2D `matrix` of words in board

    - [x] `Game` (Controller): Main controller; Manage game loop, Player (not implemented), Board, and `score`
        - Properties:
            - `board`
            - `player` (not implemented)
            - `current_word`
            - `won`
        - Methods: `process_input()`, `update()`, `render()` (moved to Renderer)

1. Set up other classes:

    - [x] `Word` (Model):
        - Properties:
            - `value`
            - `status`
            - `score`
        - Methods: `check()`

    - `Player` (Controller): Process input, store current input; Part of Game at first - not implemented
        - Properties: `current_word`
        - Methods: `process_input()`

    - [x] `Renderer` (View): Display program's state; Part of Game at first
        - Properties:
            - Class variables:
                - `COLORS`
        - Methods: `board_matrix_str()`, `render()`

2. Parse command-line arguments.

3. Initialize classes.

4. Start the game loop - runs `word_len + 1` times:

    0. Process Input: Type a word, press enter.

    1. Update: Make decisions based on user input; Check word - compare current_word with choice (target word), assign status points and calculate score; If `current_word.score == EXACT * len(current_word)` then the user wins.

    2. Render board; Color (green, yellow, red) letters based on status.

5. Display the game's result.

## File Structure

For simplicity, all the code is in `wordle.py` and the tests are in `test_wordle.py`.

```bash
├── README.md
├── test_wordle.py
├── wordle.py
└── words.json
```

## Installation

1. Clone this repository:
    ```bash
    git clone https://github.com/Matt1479/wordle
    cd wordle
    ```

2. (Optional) Change Git remote URL to avoid pushing to the original:
    ```bash
    git remote set-url origin <your_repo_url>
    git remote -v # confirm the change
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

Run the game:

```bash
python wordle.py
```

View options:

```bash
python wordle.py --help
```

Choose a custom word length:

```bash
python wordle.py -n 6
```

## Examples

### 5-Letter Example

![5-letter](screenshots/5-letter.jpg)

### 6-Letter Example

![6-letter](screenshots/6-letter.jpg)


## Testing

Run all tests:
```bash
pytest test_wordle.py
```

## References

- Inspired by my earlier OOP/TDD project: [Snake](https://github.com/Matt1479/snake)
- Uses the third-party library: [requests](https://requests.readthedocs.io)
- Optional pseudo-random word fetching from the [Random Word API](https://random-word-api.herokuapp.com/home)
- Word list (`words.json`) sourced from the API's repository [Random Word API Repository](https://github.com/RazorSh4rk/random-word-api/)

## License

[MIT](LICENSE)

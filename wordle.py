import argparse
import json
import os
import random
import requests
import sys

from colorama import init, Fore, Style
init()


class Word:
    """
    Model (data): Store word's value.

    Responsibilities:
    - Compare word with choice, store points in status.
    """

    def __init__(self, value: str, choice: str):
        self.value = value
        self.status: list[int] = self.check(choice)
        self.score: int = sum(self.status)
    
    def check(self, choice: str) -> list[int]:
        """Compare word with choice, store points in status."""
        # TODO: Fix status bug

        if choice == "":
            return []

        status: list[int] = [Board.WRONG for _ in self.value]
        choice_letter_counts: dict[str, int] = {c: choice.count(c) for c in self.value}
        
        # For every index of word
        for i in range(0, len(self.value)):
            
            # For every index of choice
            for j in range(0, len(choice)):

                # Right letter
                if self.value[i] == choice[j]:

                    # Right place
                    if i == j:
                        status[i] = Board.EXACT
                        break

                    # Wrong place
                    else:

                        if choice_letter_counts[self.value[i]] == 0:
                            status[i] = Board.WRONG

                        else:
                            status[i] = Board.CLOSE
                            choice_letter_counts[self.value[i]] -= 1
    
        return status


class Board:
    """
    Model (data): Store program's state.

    Responsibilities:
    - Store status constants:
        - EXACT == right letter, right place
        - CLOSE == right letter, wrong place
        - WRONG == wrong letter
        - EMPTY == no letter yet
    - Store board's dimensions
    - Provide a matrix representation of the current state
    """

    EXACT = 3
    CLOSE = 2
    WRONG = 1
    EMPTY = 0

    FROM_FILE = "FROM_FILE"
    FROM_API = "FROM_API"

    def __init__(
        self,
        height: int,
        width: int,
        words: list[Word] = [],
        choice: str = FROM_FILE,
        filename: str = "words.json",
        word_len: int = 5,
        seed: int | float | str | bytes | bytearray | None = None,
    ):
        # Seed from current time by default (None)
        random.seed(seed)
        
        self.height = height
        self.width = width
        self.words = words
        self.word_len = word_len
        self.valid_words = self.load(filename)
        self.choice = choice
    
    # Getter for choice
    @property
    def choice(self):
        return self._choice
    
    @choice.setter
    def choice(self, choice: str):
        if choice == Board.FROM_FILE:
            self._choice = random.choice(list(self.valid_words)) if self.valid_words else ""
        elif choice == Board.FROM_API:
            try:
                response = requests.get(
                    "https://random-word-api.herokuapp.com/word?length=" + str(self.word_len)
                )
                response.raise_for_status()
            except requests.exceptions.HTTPError as http_err:
                raise RuntimeError(f"Could not fetch word from API: {http_err}.")
            else:
                # Success (most likely!)
                try:
                    self._choice = response.json()[0]
                except IndexError:
                    raise ValueError("No data returned from API.")
        else:
            self._choice = choice
    
    def load(self, filename: str) -> set[str]:
        """Load a list of words from a file. Return it as a set."""
        if not os.path.exists(filename):
            return set()
        
        with open(filename, "r", encoding="utf-8") as f:
            try:
                return set(filter(lambda word: len(word) == self.word_len, json.load(f)))
            except json.JSONDecodeError:
                return set()

    def matrix(self) -> list[list[int]]:
        """Return a 2D matrix representation of the board."""
        # Initialize with empty cells
        m = [[Board.EMPTY for _ in range(0, self.width)] for _ in range(0, self.height)]
        
        if self.choice == "":
            return m

        # Add words to board
        for idx, word in enumerate(self.words):
            m[idx] = word.status

        return m


class Renderer:
    """
    View: Display program's state.

    Responsibilities:
    - Map status constants to colorama.Fore constants with COLORS dictionary
    - Provide a string representation of current state
    - Print program state to the terminal
    """

    COLORS: dict[int, str] = {
        Board.EXACT: Fore.GREEN,
        Board.CLOSE: Fore.YELLOW,
        Board.WRONG: Fore.RED
    }

    @classmethod
    def board_matrix_str(cls, board: Board):
        """Return a string representation of Board.matrix()."""
        m = board.matrix()
        out: str = ""

        for y in range(0, board.height):
            for x in range(0, board.width):
                if m[y][x] in Renderer.COLORS:
                    out += (
                        Renderer.COLORS[m[y][x]]
                        + board.words[y].value[x].upper()
                        + Style.RESET_ALL
                    )
            try:
                # If last letter
                if x == (len(board.words[y].value) - 1):
                    out += "\n"
            except IndexError:
                pass

        return out
    
    @classmethod
    def render(cls, board: Board):
        """Print program state (board) to the terminal."""
        print(cls.board_matrix_str(board), end="")


class Game:
    """
    Controller: Manage game loop, board, score.

    Game loop:
        Step 1: Process input
        Step 2: Update
        Step 3: Render
    """

    def __init__(self, board: Board, word: Word | None=None):
        self.board = board
        self.current_word = word
        self.won = False
    
    def process_input(self, prompt: str="", word: str | None=None) -> Word:
        """Process user input. Execute every iteration before update()."""
        if word is None:
            while True:
                try:
                    s: str = input(prompt).strip().lower()

                    # Make sure word is of correct length
                    if len(s) != self.board.word_len:
                        raise ValueError(f"Incorrect word length. Must be {self.board.word_len}.")
                    
                    # Make sure word is a valid word
                    if s not in self.board.valid_words:
                        raise ValueError("Not a valid word.")
                    
                except ValueError as ve:
                    print(ve)
                else:
                    break
            self.current_word = Word(s, self.board.choice)
        else:
            self.current_word = Word(word.strip().lower(), self.board.choice)
        
        return self.current_word
    
    def update(self) -> bool:
        """Update program state. Execute every iteration after processing input."""
        if (
            self.current_word is not None
            and isinstance(self.current_word, Word)
        ):
            self.board.words.append(self.current_word)
            
            # If correct guess, stop
            if self.current_word.score == Board.EXACT * len(self.current_word.value):
                self.won = True
                return False

        # RESET
        self.current_word = None

        # Continue with the loop
        return True


def main():
    # Initialize argparse.ArgumentParser
    parser = argparse.ArgumentParser(
        prog="wordle",
        description="Guess a 5-letter word within 6 tries (default)."
    )

    # Add an argument: n/number (word_len)
    parser.add_argument(
        "-n", "--number", default=5, help="Number of letters in a word.", type=int,
    )

    # Get command-line args
    args = parser.parse_args()

    # Initialize Game and Board
    game = Game(
        Board(
            height=args.number+1,
            width=args.number,
            word_len=args.number,
            choice="beats"
        )
    )

    # Start the game
    for _ in range(game.board.word_len+1):

        game.process_input("What's your guess? ")

        if not game.update():
            Renderer.render(game.board)
            break

        Renderer.render(game.board)
    
    if game.won:
        print("You guessed right!")
    else:
        print("The target word was:", game.board.choice)

    # TODO: README.md

    # Success
    sys.exit(0)


if __name__ == "__main__":
    main()

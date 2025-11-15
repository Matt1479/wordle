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

    def __init__(
        self, height: int, width: int, words: list[str] = [], choice: str | None = None
    ):
        self.height = height
        self.width = width
        self.words = words
        self.choice = choice

    def matrix(self) -> list[list[int]]:
        """Return a 2D matrix representation of the board."""
        # Initialize with empty cells
        m = [[Board.EMPTY for _ in range(0, self.width)] for _ in range(0, self.height)]
        
        if self.choice is None:
            return m

        # Add words to board
        for idx, word in enumerate(self.words):

            # Status: initially wrong
            status = [Board.WRONG for _ in word]

            choice_letter_counts = {c: self.choice.count(c) for c in word}
            
            # For every index of word
            for i in range(len(word)):
                
                # For every index of choice
                for j in range(len(self.choice)):

                    # Right letter
                    if word[i] == self.choice[j]:

                        # Right place
                        if i == j:
                            status[i] = Board.EXACT
                            # choice_letter_counts[word[i]] -= 1
                            break

                        # Wrong place
                        else:
                            if choice_letter_counts[word[i]] == 0:
                                status[i] = Board.WRONG
                            else:
                                status[i] = Board.CLOSE
                                choice_letter_counts[word[i]] -= 1
            
            m[idx] = status
            # TODO: m[idx] = Word(word, self.choice).status

        return m


class Game:
    """
    Controller: Manage game loop, board, score.

    Game loop:
        Step 1: Process input
        Step 2: Update
        Step 3: Render
    """

    def __init__(self, board: Board, word: str=""):
        self.board = board
        self.word = word
    
    def process_input(self, prompt: str="", word: str | None=None):
        """Process user input. Execute every iteration before update()."""
        if word is None:
            self.word = input(prompt).strip().lower()
        else:
            self.word = word.strip().lower()
        
        return self.word
    
    def update(self):
        """Update program state. Execute every iteration after processing input."""
        # TODO: Calculate score

        # TODO: If correct guess, stop

        # RESET
        self.word = ""

        # Continue with the loop
        return True
    
    def render(self):
        """Print program state (board) to the terminal."""
        # TODO: Print board to the terminal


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


def main():
    ...


if __name__ == "__main__":
    main()

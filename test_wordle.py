import pytest
import requests

from wordle import Word, Board, Renderer, Game

from colorama import init, Fore, Style
init()


def test_board_init():
    board = Board(height=6, width=5)
    assert board.height == 6 and board.width == 5


def test_board_load_from_file_valid():
    board = Board(height=6, width=5)
    assert board.valid_words
    assert board.choice != ""


def test_board_load_from_file_invalid_filename():
    board = Board(height=6, width=5, filename="invalid.json")
    assert not board.valid_words
    assert board.choice == ""


# def test_board_load_invalid_file_type():
#     # "invalid.json": a file with an invalid JSON file
#     board = Board(height=6, width=5, filename="invalid.json")
#     assert not board.valid_words


def test_board_load_from_api_valid(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            pass
        def json(self):
            return ["lucid"]

    monkeypatch.setattr("wordle.requests.get", lambda url: MockResponse())

    board = Board(height=6, width=5, choice=Board.FROM_API)
    assert board.choice == "lucid"


def test_board_load_from_api_http_error(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            raise requests.exceptions.HTTPError("Could not fetch data.")

    monkeypatch.setattr("wordle.requests.get", lambda url: MockResponse())

    with pytest.raises(RuntimeError) as exc:
        Board(height=6, width=5, choice=Board.FROM_API)
    
    assert "Could not fetch data." in str(exc.value)


def test_board_load_from_api_empty(monkeypatch):
    class MockResponse:
        def raise_for_status(self):
            pass
        def json(self):
            return []

    monkeypatch.setattr("wordle.requests.get", lambda url: MockResponse())

    with pytest.raises(ValueError):
        Board(height=6, width=5, choice=Board.FROM_API)


def test_board_matrix_empty():
    board = Board(height=4, width=3)
    assert board.matrix() == [
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY]
    ]


def test_board_matrix_populated():
    choice = "lucid"

    board = Board(
        height=6, width=5,
        choice=choice,
        words=[
            Word("hello", choice),
            Word("world", choice)
        ]
    )
    assert board.matrix() == [
        [Board.WRONG, Board.WRONG, Board.CLOSE, Board.WRONG, Board.WRONG],
        [Board.WRONG, Board.WRONG, Board.WRONG, Board.CLOSE, Board.EXACT],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY]
    ]


def test_renderer_board_matrix_str():
    choice = "lucid"

    game = Game(
        Board(
            height=2, width=5,
            choice=choice,
            words=[
                Word("world", choice)
            ]
        )
    )
    assert Renderer.board_matrix_str(game.board) == (
          Fore.RED      + "W" + Style.RESET_ALL
        + Fore.RED      + "O" + Style.RESET_ALL
        + Fore.RED      + "R" + Style.RESET_ALL
        + Fore.YELLOW   + "L" + Style.RESET_ALL
        + Fore.GREEN    + "D" + Style.RESET_ALL
        + "\n"
    )


def test_game_process_input():
    game = Game(Board(height=6, width=5))
    assert game.process_input("", "   hELLo   ").value == "hello"


def test_game_update_true():
    game = Game(
        board=Board(
            height=6, width=5,
            choice="hello"
        )
    )
    game.process_input("", "world")

    # Do continue (user did not win)
    assert game.update()


def test_game_update_false():
    game = Game(
        board=Board(
            height=6, width=5,
            choice="hello"
        )
    )
    game.process_input("", "hello")

    # Do not continue (user did win)
    assert not game.update()


def test_word_init():
    word = Word("hello", "world")
    assert word.value == "hello"


def test_word_check_exact():
    s = "hello"

    word = Word(value=s, choice=s)
    assert word.score == Board.EXACT * len(s)
    assert word.status == [Board.EXACT for _ in s]


def test_word_check_wrong_exact():
    status = [Board.WRONG, Board.EXACT, Board.WRONG, Board.EXACT, Board.EXACT]

    word = Word(value="tests", choice="beats")
    assert word.score == sum(status)
    assert word.status == status


def test_word_check_exact_wrong_close():
    s = "coral"
    status = [Board.EXACT, Board.WRONG, Board.WRONG, Board.WRONG, Board.CLOSE]

    word = Word(value=s, choice="clung")
    assert word.score == sum(status)
    assert word.status == status

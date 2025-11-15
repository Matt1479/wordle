from main import Board, Game, Word


def test_board_init():
    board = Board(height=6, width=5)
    assert board.height == 6 and board.width == 5


def test_board_matrix_empty():
    board = Board(height=4, width=3)
    assert board.matrix() == [
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY]
    ]


def test_board_matrix_populated():
    board = Board(
        height=6, width=5,
        words=[
            "HELLO",
            "WORLD"
        ],
        choice="LUCID"
    )
    assert board.matrix() == [
        [Board.WRONG, Board.WRONG, Board.CLOSE, Board.WRONG, Board.WRONG],
        [Board.WRONG, Board.WRONG, Board.WRONG, Board.CLOSE, Board.EXACT],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY],
        [Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY, Board.EMPTY]
    ]


def test_game_process_input():
    game = Game(Board(height=6, width=5))
    assert game.process_input("", "   hELLo   ") == "hello"


def test_word_check_exact():
    s = "hello"

    word = Word(s)
    assert word.check(s) == {
        "score": Board.EXACT * len(s),
        "status": [Board.EXACT for _ in s]
    }


def test_word_check_exact_close_wrong():
    s = "coral"
    status = [Board.EXACT, Board.WRONG, Board.WRONG, Board.WRONG, Board.CLOSE]

    word = Word(s)
    assert word.check("clung") == {
        "score": sum(status),
        "status": status
    }

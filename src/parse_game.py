import chess
import chess.pgn


def read_rating(value: str | None) -> int | None:
    if value is None:
        return None
    try:
        return int(value)
    except ValueError:
        return None


def parse_game(game: chess.pgn.Game) -> dict:
    headers = game.headers
    board = game.board()
    moves = []

    for node in game.mainline():
        evaluation = node.eval()
        score = evaluation.white() if evaluation is not None else None

        moves.append({
            "move_number": board.fullmove_number,
            "color": "white" if board.turn == chess.WHITE else "black",
            "san": board.san(node.move),
            "clock_seconds": node.clock(),
            "eval_cp": score.score() if score is not None else None,
            "mate_in": score.mate() if score is not None else None,
        })

        board.push(node.move)

    return {
        "site": headers.get("Site"),
        "white": headers.get("White"),
        "black": headers.get("Black"),
        "white_elo": read_rating(headers.get("WhiteElo")),
        "black_elo": read_rating(headers.get("BlackElo")),
        "time_control": headers.get("TimeControl"),
        "opening": headers.get("Opening"),
        "eco": headers.get("ECO"),
        "result": headers.get("Result"),
        "moves": moves,
    }
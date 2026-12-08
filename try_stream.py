from io import TextIOWrapper
import chess.pgn
from src.download import archive_url
import zstandard
import requests
from contextlib import contextmanager
from io import StringIO
from src.parse_game import parse_game

def preview_games(year:int, month:int, limit:int) ->None:
    with open_archive_text(year,month) as text:
        for i in range(limit):
            game = chess.pgn.read_game(text)
            if game is None:
                break
            print(parse_game(game))
@contextmanager
def open_archive_text(year:int, month:int) -> None:
    with requests.get(archive_url(year,month), stream = True, timeout = 30) as response:
        response.raise_for_status()
        decompressor = zstandard.ZstdDecompressor()
        with decompressor.stream_reader(response.raw) as reader:
            with TextIOWrapper(reader, encoding="utf-8") as text:
               yield text
if __name__ == "__main__":
    preview_games(2026, 11, 3)
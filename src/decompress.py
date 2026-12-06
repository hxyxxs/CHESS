import zstandard as zstd
from pathlib import Path
import subprocess

ROOT_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = ROOT_DIR/ "data" / "raw" / "games.pgn.zst"
OUTPUT_PATH = ROOT_DIR/ "data" / "raw" / "games.pgn"
def decompress(input_path:str | Path, output_path:str | Path) -> None:
    output_path = Path(output_path)
    temp_path = output_path.with_suffix(output_path.suffix + ".part")
    try:
        subprocess.run(["zstd", "--test", str(input_path)], check=True)
        with open(input_path, "rb") as f:
            decompressor = zstd.ZstdDecompressor()
            with decompressor.stream_reader(f) as reader:
                with open(temp_path, "wb") as target:
                    while True:
                        data = reader.read(64*1024)
                        if not data:
                            break
                        target.write(data)
                temp_path.replace(output_path)
    except zstd.ZstdError as w:
        print(f"Error: {w}")
        raise
    except OSError as e:
        print(f"Error:{e}")
        raise
    finally:
        temp_path.unlink(missing_ok=True)
    print("Done")
if __name__ == "__main__":
    decompress(INPUT_PATH, OUTPUT_PATH)

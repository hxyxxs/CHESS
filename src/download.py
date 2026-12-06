
import requests
import subprocess
from pathlib import Path

def archive_name(year: int, month: int) -> str:
    return f"lichess_db_standard_rated_{year}-{month:02d}.pgn.zst"
def archive_url(year: int, month: int) -> str:
    name = archive_name(year, month)
    return f"https://database.lichess.org/standard/{name}"
OUTPUT_PATH = Path(__file__).resolve().parent.parent/ "data" / "raw" / "games.pgn.zst"
def download(url:str, output_path:str | Path)->None:
    output_path = Path(output_path)
    temp_path = output_path.with_suffix(output_path.suffix + ".part")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        with requests.get(url,stream = True,timeout=30) as response:
            response.raise_for_status()
            count = 0
            with open(temp_path,'wb') as f:
                for chunk in response.iter_content(chunk_size=64*1024):
                    count += len(chunk)
                    f.write(chunk)
            header =  response.headers.get("Content-Length")
            if header is not None:
                header = int(header)
                if count!= header:
                    raise RuntimeError(f"Ожидалось {header} байт, получено {count}")
            subprocess.run(["zstd", "--test", str(temp_path)], check=True)
            temp_path.replace(output_path)
    except requests.exceptions.HTTPError as e:
        print(f"Error: {e}")
        raise
    except requests.exceptions.Timeout as timeo:
        print(f"Timeout: {timeo}")
        raise
    except requests.exceptions.ConnectionError as connect:
        print(f"Connection Error: {connect}")
        raise
    except requests.exceptions.ChunkedEncodingError as chke:
        print(f"Chunked Encoding: {chke}")
        raise
    except requests.exceptions.RequestException as err:
        print(f"Request Exception: {err}")
        raise
    except OSError as e:
        print(f"OS Error: {e}")
        raise
    finally:
        temp_path.unlink(missing_ok=True)
    print("DONE")
if __name__ == "__main__":
    download("https://database.lichess.org/standard/lichess_db_standard_rated_2013-01.pgn.zst", OUTPUT_PATH)


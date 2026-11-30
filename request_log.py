from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / "logs" / "requests.txt"


def log_request(
    action: str, details: str, status: str, file_path: str | Path = LOG_FILE
) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    details = details.replace("\n", " ").replace("\r", " ")
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as file:
        file.write(f"{timestamp} | {action} | {details} | status={status}\n")


def show_request_history(file_path: str | Path = LOG_FILE) -> None:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            history = file.read()
        print(history.rstrip() or "No request history yet.")
    except FileNotFoundError:
        print("No request history yet.")
    except (OSError, UnicodeError):
        print("Could not read request history.")

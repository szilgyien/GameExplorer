import json
from pathlib import Path

FAVORITES_FILE = Path(__file__).resolve().parent / "data" / "favorites.json"


def load_favorites(file_path: str | Path = FAVORITES_FILE) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            favorites = json.load(file)
    except FileNotFoundError:
        return []
    if not isinstance(favorites, list) or not all(
        isinstance(item, dict) and "id" in item and "name" in item for item in favorites
    ):
        raise ValueError("Invalid favorites file structure.")
    return favorites


def save_favorites(file_path: str | Path, favorites: list[dict]) -> None:
    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    with temporary.open("w", encoding="utf-8") as file:
        json.dump(favorites, file, indent=4, ensure_ascii=False)
    temporary.replace(path)


def create_favorite(game: dict) -> dict:
    return {
        "id": game["id"],
        "name": game["name"],
        "released": game.get("released"),
        "rating": game.get("rating"),
    }


def find_favorite(favorites: list[dict], game_id: int) -> dict | None:
    for favorite in favorites:
        if favorite["id"] == game_id:
            return favorite
    return None


def add_favorite(favorites: list[dict], game: dict) -> bool:
    if find_favorite(favorites, game["id"]) is not None:
        return False
    favorites.append(create_favorite(game))
    return True

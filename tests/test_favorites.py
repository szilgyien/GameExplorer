import pytest

from favorites import (
    add_favorite,
    create_favorite,
    find_favorite,
    load_favorites,
    save_favorites,
)

GAME = {
    "id": 10,
    "name": "Test Game",
    "released": "2024-01-01",
    "rating": 4.5,
    "description": "Do not save this",
}


def test_create_favorite() -> None:
    assert create_favorite(GAME) == {
        "id": 10,
        "name": "Test Game",
        "released": "2024-01-01",
        "rating": 4.5,
    }


def test_add_favorite() -> None:
    favorites = []
    result = add_favorite(favorites, GAME)
    assert result is True
    assert favorites == [create_favorite(GAME)]


def test_duplicate_favorite() -> None:
    favorites = [create_favorite(GAME)]
    assert add_favorite(favorites, GAME) is False
    assert len(favorites) == 1


def test_find_missing_favorite() -> None:
    assert find_favorite([create_favorite(GAME)], 99) is None


def test_save_and_load(tmp_path) -> None:
    path = tmp_path / "data" / "favorites.json"
    favorites = [create_favorite(GAME)]
    save_favorites(path, favorites)
    assert load_favorites(path) == favorites


def test_missing_file(tmp_path) -> None:
    assert load_favorites(tmp_path / "missing.json") == []


def test_corrupt_file(tmp_path) -> None:
    path = tmp_path / "favorites.json"
    path.write_text("broken json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_favorites(path)

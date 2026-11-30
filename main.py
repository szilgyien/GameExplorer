from api_client import get_game_details, get_popular_games, search_games
from favorites import (
    FAVORITES_FILE,
    add_favorite,
    find_favorite,
    load_favorites,
    save_favorites,
)
from request_log import show_request_history


def read_game_id() -> int | None:
    try:
        game_id = int(input("Game ID: "))
        if game_id <= 0:
            raise ValueError
        return game_id
    except ValueError:
        print("Enter a positive integer.")
        return None


def show_game_details() -> None:
    game_id = read_game_id()
    if game_id is None:
        return
    game = get_game_details(game_id)
    if game is None:
        return
    print(f"Name: {game.get('name')}")
    print(f"Released: {game.get('released') or 'Unknown'}")
    print(f"Rating: {game.get('rating')}")
    print(f"Metacritic: {game.get('metacritic')}")
    print(f"Average playtime: {game.get('playtime')} hours")
    print("Genres:")
    for genre in game.get("genres") or []:
        print(f"- {genre['name']}")
    print("Data source: https://rawg.io/")


def show_games(games: list[dict] | None) -> None:
    if games is None:
        print("Could not retrieve games.")
        return
    if not games:
        print("No games found.")
        return
    for index, game in enumerate(games, start=1):
        print(f"{index}. {game['name']} (ID: {game['id']})")
        print(f"   Released: {game.get('released') or 'Unknown'}")
        print(f"   Rating: {game.get('rating')}")
    print("Data source: https://rawg.io/")


def handle_add_favorite() -> None:
    game_id = read_game_id()
    if game_id is None:
        return
    try:
        favorites = load_favorites()
        if find_favorite(favorites, game_id) is not None:
            print("Game is already in favoreites.")
            return
        game = get_game_details(game_id)
        if game is not None and add_favorite(favorites, game):
            save_favorites(FAVORITES_FILE, favorites)
            print("GAme added to favorites.")
    except (OSError, ValueError, KeyError):
        print("Could not load or save favorites. Check the JSON file.")


def handle_show_favorites() -> None:
    try:
        show_games(load_favorites())
    except (OSError, ValueError, KeyError):
        print("Could not read favoreites. Check the JSON file.")


def handle_search() -> None:
    query = input("Search: ").strip()
    if not query:
        print("Enter a search term")
        return
    show_games(search_games(query))


def show_menu() -> None:
    print("\n=== GAME EXPLORER ===")
    print("1. Search games")
    print("2. Show popular games")
    print("3. Show game details")
    print("4. Add game to favorites")
    print("5. Show favorites")
    print("6. Show request history")
    print("7. Exit")


def main() -> None:
    while True:
        show_menu()
        choice = input("Choose an option: ").strip()
        if choice == "1":
            handle_search()
        elif choice == "2":
            show_games(get_popular_games())
        elif choice == "3":
            show_game_details()
        elif choice == "4":
            handle_add_favorite()
        elif choice == "5":
            handle_show_favorites()
        elif choice == "6":
            show_request_history()
        elif choice == "7":
            break
        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()

import requests

USERNAME = "huynopro613"
HEADERS = {"User-Agent": "chess-review-project"}

def get_json(url):
    response = requests.get(url, headers=HEADERS, timeout=5)
    response.raise_for_status()
    return response.json()



def get_last_game(username):
    url = f"https://api.chess.com/pub/player/{username}/games/archives"

    archives = get_json(url)["archives"]
    last_url = archives[-1]
    last_game = get_json(last_url)["games"][-1]

    return last_game

if __name__ == "__main__":
    game = get_last_game(USERNAME)
    print(game["pgn"])
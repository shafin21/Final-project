import json

from game import ReadMyMindGame
from hatim import generate_secret_hex


def load_game_data(filename="game_data.json"):
    """Loads game settings from the JSON file.

    Primary author: Group integration.
    Technique: None.
    """
    with open(filename, "r", encoding="utf-8") as file:
        game_data = json.load(file)

    return game_data

def main():
    game_data = load_game_data()
    play_again = "yes"
    while play_again.lower() == "yes":
        secret_hex = generate_secret_hex(
            game_data ["key_length"]
        )
        
        game = ReadMyMindGame
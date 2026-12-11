import json

from game import ReadMyMindGame
from hatim import generate_secret_hex


def load_game_data(filename="game_data.json"):
    """Loads the game settings from a JSON file.

    Primary author: Group integration.
    Technique: None.

    Args:
        filename (str): path to the settings file.
            (Default: "game_data.json")

    Returns:
        dict: the game settings, with keys for the message,
            the number of attempts, the key length, and the
            name of the secret file.
    """
    with open(filename, "r", encoding="utf-8") as file:
        game_data = json.load(file)

    return game_data


def main():
    """Runs the Read My Mind game.

    Primary author: Group integration.
    Technique: None.

    Side effects:
        Reads the settings file, creates the secret message file,
        prompts the player for input, and prints to stdout.
    """
    game_data = load_game_data()

    play_again = "yes"

    while play_again.lower() == "yes":

        secret_hex = generate_secret_hex(
            game_data["key_length"]
        )

        game = ReadMyMindGame(
            secret_hex,
            game_data["message"],
            game_data["max_attempts"],
            game_data["secret_filename"]
        )

        print("\nWelcome to Read My Mind!")
        print("Guess the secret hexadecimal key.")

        print(
            f"The key contains {game_data['key_length']} digits."
        )

        print(f"You have {game.max_attempts} attempts.\n")

        while not game.finished:

            print(
                f"Attempt {game.attempts + 1} "
                f"of {game.max_attempts}"
            )

            user_guess = input("Enter your guess: ")

            try:
                result = game.play_turn(user_guess)
                
                if result.get("invalid", False):
                    print("\n" + result["feedback"])
                    print()
                    continue

                print("\n" + result["feedback"])

                print(
                    f"Possible keys remaining: "
                    f"{result['possible_count']}"
                )

                print(f"\n{game}")

                if result["hint"] is not None:
                    print("\nHint:", result["hint"])

                if result["won"]:
                    print("\nCorrect! You read my mind!")

                    print("\nYour secret message:")

                    print(result["message"])

                elif result["finished"]:
                    print("\nGame over! You ran out of attempts.")

                    print(f"The secret key was: {secret_hex}")

            except ValueError as error:
                print("\n", error)

            print()


        print("Your attempts ranked by score:")

        ranked_attempts = game.get_ranked_attempts()

        for attempt in ranked_attempts:
            print(
                f"Guess: {attempt['guess']} | "
                f"Score: {attempt['score']}"
            )

        play_again = input(
            "\nWould you like to play again? (yes/no): "
        ).strip().lower()

        while play_again not in ["yes", "no"]:
            play_again = input(
                "Please enter yes or no: "
            ).strip().lower()

    print("\nThanks for playing Read My Mind!")


if __name__ == "__main__":
    main()
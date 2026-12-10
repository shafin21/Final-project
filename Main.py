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

<<<<<<< HEAD
            guesses.append(guess)

            result = evaluate_guess(guesses, target_hex)

            print(result)
            if guess != target_hex and len(guesses) < 3:
                print("Hint: Hex uses digits 0-9 and letters A-F, and converts to 4-bit binary.")

            if guess == target_hex:
                message = decode_hex_message(
                    guess, secret_key, filename
                )
                print(message)
                score += 1
                print(f"Current score: {score}")
                break
        
        play_again = input(
            "\nWould you like to play again? (yes/no): "
        ).strip().lower()
            
        if play_again == "no":
                print("\nThanks for playing Read My Mind!")
                break

        elif play_again != "yes":
                print("Welcome Back!")
                break
        else:
                print("\nInvalid Choice, Shutting Down.")
                break


if __name__ == "__main__":
    main()
    
user_guess = input("Enter your guess: ")

try:
                result = game.play_turn(user_guess)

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
=======
            print(
                f"Attempt {game.attempts + 1} "
                f"of {game.max_attempts}"
            )
>>>>>>> 7c5d9cc6976440bbe9a802d724de89d319175e3a

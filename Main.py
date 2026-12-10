from shafin import create_secret_file
from hatim import validate_hex
from francisca import evaluate_guess
from Abraham import decode_hex_message

def main():

    filename = "secret.txt"
    score = 0
    round_number = 1
    
    while True:
        round_number += 1
        print(f"\n--- Starting Round {round_number} ---")

        create_secret_file(
            "Good job!! You found the secret message.",
            filename
        )

        target_hex = "41"
        secret_key = "01000001"
        guesses = []

        print("\nWelcome to Read My Mind!")
        print("Guess the secret hexadecimal key.")
        print("You have 3 attempts.")

        while len(guesses) < 3:

            guess = input("Enter your guess: ").strip()
            print(f"Attempt {len(guesses) + 1} of 3")

            try:
                validate_hex(guess)
            except ValueError as error:
                print(error)
                continue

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

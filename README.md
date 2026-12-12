## Project description

Read My Mind is a text-based guessing game written in Python. The computer
generates a random four-digit hexadecimal key and encrypts a hidden message
with it. The player has six attempts to guess the key, getting feedback after
each guess about how many digits are correct and how many are in the right
position, along with hints partway through. Guessing the key decrypts the
message and reveals it.

Main.py
Starts and runs the game. Loads the settings, creates a game object,
takes guesses from the player, and prints the results.

game.py
Contains the ReadMyMindGame class, which holds the game's state and
connects the functions from all four member files.

game_data.json
Stores the game settings — the hidden message, number of attempts,
key length, and the name of the secret file.


hatim.py

Generates the random hexadecimal key, checks that player
guesses are valid, and builds the hints shown during the game.

FUNCTIONS:

generate_secret_hex(length=4)
Returns a random hexadecimal string. Sets how many digits, defaulting to four.

validate_hex(user_input, expected_length=4)
Checks that a guess is made only of hexadecimal digits and
is the expected length and returns True or False.

generate_hint(target_hex)
Returns a hint giving the first digit of the key the last
digit and whether the two middle digits are the same or
different.

generate_smart_hint(possible_keys, target_hex, revealed_positions)
Looks at the keys still possible after the player's guesses,
finds the unrevealed position where the most different digits
are still possible, and reveals that one. Returns the hint and
the position it revealed.


shafin.py 

Compress the hidden message and save it to a file. Load the hidden message when
the player guesses the correct key.

FUNCTION:

compress_message(message) Compresses the message by counting the characters
repeated next to each other. This helps to shorten the message before saving
it.

decompress_message (compressed_message) Reads the compressed message and
converts it back to original by repeating each character as
many times as stored.

create_secret_file(message, filename = "secret.txt") Compresses the secret 
message and stores it in a text file. Uses "secret.txt" as the default
filename, but another filename can be used.

load_secret_file(filename) ' Opens the file and reads the compressed message, 
decompressing it so that the original hidden message can be shown in-game. 

francisca.py
Evaluates player guesses against the target key, formats feedback, ranks
attempts by score, and filters candidate hexadecimal keys against prior
feedback.

FUNCTIONS:

evaluate_guess(user_guess, target_value)
Counts exact positional matches and misplaced digits between a guess and
the target hexadecimal value, returning a dictionary with 'exact' and
'misplaced' counts.

format_feedback(feedback)
Formats the exact and misplaced match counts into a readable string for
the player.

rank_attempts(attempt_history)
Sorts past guess attempts from highest to lowest score using a key
function with sorted().

find_possible_keys(guess_history, feedback_history)
Generates candidate hexadecimal keys and returns those consistent with all
recorded guesses and feedback.


Abraham.py

Converts hexadecimal values into binary, encrypts the hidden message
with the secret key, and decrypts it when the player guesses correctly.

FUNCTIONS:

hex_to_binary(hex_value)
Converts a hexadecimal string into its binary form, four bits per
hexadecimal digit.

encrypt_message(message, secret_hex)
Encrypts the message by XORing each of its bytes against a byte of
the key, repeating the key as needed. Returns the result as a
hexadecimal string.

decrypt_message(encrypted_message, secret_hex)
Reverses the encryption. XOR is its own inverse, so the same
operation restores the original text.

decode_hex_message(hex_value, secret_key, filename="secret.txt")
Checks the player's guess against the secret key and, if it matches,
reads and decrypts the hidden message. Otherwise returns a message
saying the key could not decode it.


Group Integration

game.py
ReadMyMindGame class — Connects the functions from each team member's file and manages the overall game.
__init__() — Initializes the game settings, player information, and game state.
__str__() — Displays the current number of attempts and score.
play_turn() — Processes guesses, updates the game state, calculates scores, and handles feedback and hints.
get_ranked_attempts() — Connects the attempt history to the ranking function.

Main.py
main() — Loads the game settings, creates the game instance, and runs the gameplay and replay process.
if __name__ == "__main__": — Starts the program when Main.py is run directly.

## How to run

1. Download all project files into the same folder.
2. Open that folder in Visual Studio Code.
3. Open the terminal.
4. Run:

   python Main.py

The program takes no command-line arguments. It reads its settings from
game_data.json, which must be in the same folder.

## How to play

The computer picks a random four-digit hexadecimal key — digits 0-9 and
letters A-F. You get six attempts.

Type a four-character guess at the prompt. Anything that isn't four
hex characters is rejected and doesn't cost you an attempt.

After each guess you're told:

Correct digits in the correct position — right digit, right slot.

Correct digits in the wrong position — the digit is in the key, but
somewhere else.

Possible keys remaining — how many of the 65,536 possible keys still
fit everything you've been told.

Score — 10 points per digit in the right place, 5 per correct digit in
the wrong place.

You get a hint after your second and fourth guesses.

Guess the key and the hidden message is revealed. Use all six attempts
and the game shows you what the key was. Either way you'll see your
guesses ranked by score and be asked if you want to play again.



SOURCES:

Python random module
https://docs.python.org/3/library/random.html
Used random.choice() to pick one character at a time from
the string "0123456789ABCDEF", building the key one digit
per loop.

Python re module
https://docs.python.org/3/library/re.html
Used re.fullmatch() rather than re.match(). match() only
checks the start of a string, so a guess like "A1B2XYZ"
would pass by matching its first four characters.
fullmatch() requires the whole string to match, which
rejects anything longer than the key.
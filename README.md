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
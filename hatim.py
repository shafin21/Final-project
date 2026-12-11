
"""Hatim Gawiesh
GitHub: WorkingHatim
Functions: generate_secret_hex, validate_hex, generate_hint, 
generate_smart_hint
"""

import random
import re


def generate_secret_hex(length=4):
    """Generates a random hexadecimal key.

    Primary author: Hatim.
    Technique: None.
    """
    characters = "0123456789ABCDEF"

    secret_hex = ""

    for number in range(length):
        secret_hex += random.choice(characters)

    return secret_hex


def validate_hex(user_input, expected_length=4):
    """Checks whether a guess is a valid hexadecimal key.

    Primary author: Hatim.
    Technique: Regular expressions.
    """
    """Args:
        user_input (str): the guess entered by the player.
        expected_length (int): how many digits the key has.
            (Default: 4)

    Returns:
        bool: True if the input is valid hexadecimal of the
            expected length, False otherwise.
    """
    pattern = rf"[0-9A-Fa-f]{{{expected_length}}}"

    return re.fullmatch(pattern, user_input) is not None


def generate_hint(target_hex):
    """Creates a hint using the first, middle, and last digits.

    Primary author: Hatim.
    Technique: Sequence unpacking.
    """
    first, *middle, last = target_hex

    if len(middle) >= 2 and middle[0] == middle[-1]:
        middle_hint = "The first and last middle digits are the same."
    elif len(middle) >= 2:
        middle_hint = "The first and last middle digits are different."
    else:
        middle_hint = "There is only one middle digit."

    return (
        f"The first digit is {first}. "
        f"The last digit is {last}. "
        f"{middle_hint}"
    )
def generate_smart_hint(possible_keys, target_hex, revealed_positions):
    """Finds the unrevealed position with the most variation.

    Primary author: Hatim.
    Technique: Original hint selection algorithm.

    Compares the keys still possible after the player's guesses and
    reveals the digit from the position whose value is least certain.
    """
    best_position = None
    highest_variation = 1

    for index in range(len(target_hex)):

        if index in revealed_positions:
            continue

        different_digits = set()

        for key in possible_keys:
            different_digits.add(key[index])

        if len(different_digits) > highest_variation:
            highest_variation = len(different_digits)
            best_position = index

    if best_position is None:
        return None, None

    hint = (
        f"The digit at position {best_position + 1} "
        f"is {target_hex[best_position]}."
    )

    return hint, best_position


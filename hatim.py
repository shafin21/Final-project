
"""Hatim Gawiesh
GitHub: WorkingHatim
Functions: generate_secret_hex, validate_hex, generate_hint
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



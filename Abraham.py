
from shafin import load_secret_file


def hex_to_binary(hex_value):
    """Converts a hexadecimal value into binary.

    Primary author: Abraham.
    Technique: List comprehensions.
    """
    try:
        binary_value = "".join(
            [format(int(character, 16), "04b")
             for character in hex_value.upper()]
        )

        return binary_value

    except ValueError:
        raise ValueError("Invalid hexadecimal value.")


def decode_hex_message(hex_value, secret_key, filename="secret.txt"):
    """Checks the key and retrieves the hidden message.

    Primary author: Abraham.
    Technique: Conditional expressions.
    """
    binary_value = hex_to_binary(hex_value)

    message = (
        load_secret_file(filename)
        if binary_value == secret_key
        else "The key could not decode the message."
    )

    return message

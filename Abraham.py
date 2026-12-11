from shafin import load_secret_file


def hex_to_binary(hex_value):
    """Converts a hexadecimal value into binary.

    Args:
        hex_value (str): A hexadecimal string to convert into binary.

    Returns:
        str: The binary representation of the hexadecimal value,
        using four bits per hexadecimal digit.

    Raises:
        ValueError: If the input contains an invalid hexadecimal digit.

    Primary author: Abraham.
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

    Args:
        hex_value (str): The hexadecimal key entered by the player.
        secret_key (str): The correct hexadecimal key.
        filename (str, optional): The name of the file containing the
            encrypted message. Defaults to "secret.txt".

    Returns:
        str: The decrypted hidden message if the key matches, or a
        message explaining that the key could not decode it.

    Raises:
        ValueError: If either key contains invalid hexadecimal digits
        or if the encrypted message cannot be decrypted.

    Primary author: Abraham.
    """
    binary_value = hex_to_binary(hex_value)
    secret_binary = hex_to_binary(secret_key)

    message = (
        decrypt_message(load_secret_file(filename), secret_key)
        if binary_value == secret_binary
        else "The key could not decode the message."
    )

    return message

def encrypt_message(message, secret_hex):
    """Encrypts a message using a repeating hexadecimal key.

    Args:
        message (str): The original message to encrypt.
        secret_hex (str): The hexadecimal secret key used for encryption.

    Returns:
        str: The encrypted message represented as a hexadecimal string.

    Raises:
        ValueError: If the secret key is not valid hexadecimal or is empty.

    Primary author: Abraham.
    """
    message_bytes = message.encode("utf-8")
    key_bytes = bytes.fromhex(secret_hex)

    encrypted_bytes = bytearray()

    for index in range(len(message_bytes)):
        key_byte = key_bytes[index % len(key_bytes)]
        encrypted_byte = message_bytes[index] ^ key_byte
        encrypted_bytes.append(encrypted_byte)

    return encrypted_bytes.hex()


def decrypt_message(encrypted_message, secret_hex):
    """Decrypts a message using a repeating hexadecimal key.

    Args:
        encrypted_message (str): The encrypted message in hexadecimal form.
        secret_hex (str): The hexadecimal secret key used for decryption.

    Returns:
        str: The original decrypted message.

    Raises:
        ValueError: If the encrypted message or secret key is invalid
        hexadecimal, if the key is empty, or if the decrypted bytes
        are not valid UTF-8 text.

    Primary author: Abraham.
    """
    encrypted_bytes = bytes.fromhex(encrypted_message)
    key_bytes = bytes.fromhex(secret_hex)

    decrypted_bytes = bytearray()

    for index in range(len(encrypted_bytes)):
        key_byte = key_bytes[index % len(key_bytes)]
        decrypted_byte = encrypted_bytes[index] ^ key_byte
        decrypted_bytes.append(decrypted_byte)

    return decrypted_bytes.decode("utf-8")


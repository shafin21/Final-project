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
    secret_binary = hex_to_binary(secret_key)

    message = (
        decrypt_message(load_secret_file(filename), secret_key)
        if binary_value == secret_binary
        else "The key could not decode the message."
    )

    return message

def encrypt_message(message, secret_hex):
    """Encrypts a message using a repeating hexadecimal key.

    Primary author: Abraham.
    Technique: Original XOR encryption algorithm.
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

    Primary author: Abraham.
    Technique: Original XOR decryption algorithm.
    """
    encrypted_bytes = bytes.fromhex(encrypted_message)
    key_bytes = bytes.fromhex(secret_hex)

    decrypted_bytes = bytearray()

    for index in range(len(encrypted_bytes)):
        key_byte = key_bytes[index % len(key_bytes)]
        decrypted_byte = encrypted_bytes[index] ^ key_byte
        decrypted_bytes.append(decrypted_byte)

    return decrypted_bytes.decode("utf-8")


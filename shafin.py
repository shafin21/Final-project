def create_secret_file(message, filename="secret.txt"):
    """Compresses and saves the hidden message in a file.

    Args:
        message: The hidden message that will be saved.
        filename: The name or path of the file where the message
            will be stored. Defaults to "secret.txt".

    Returns:
        The name of the file containing the hidden message.

    Side Effects:
        Compresses the message and writes it to the specified file.

    Raises:
        ValueError: If the hidden message is empty.

    Primary author: Shafin.
    """
    
    if not message.strip():
        raise ValueError("The hidden message cannot be empty.")
    
    compressed_message = compress_message(message)

    with open(filename, "w", encoding="utf-8") as file:
        file.write(compressed_message)
        
    return filename

def load_secret_file(filename):
    """Reads and decompresses the hidden message from a file.

    Args:
        filename: The name or path of the file containing
            the compressed message.

    Returns:
        The original hidden message as a string.

    Side Effects:
        Opens and reads the specified file.

    Raises:
        ValueError: If the file does not exist or contains no message.

    Primary author: Shafin.
    """
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            compressed_message = file.read()
            
        if not compressed_message:
            raise ValueError("The hidden messgae file is empty.")
        
        return decompress_message(compressed_message)
    
    except FileNotFoundError:
        raise ValueError("The Hidden message file not found.")
    
def compress_message(message):
    """Compresses repeated characters in a message using run-length encoding.

    Args:
        message: The original message that will be compressed.

    Returns:
        A string containing the compressed message.

    Primary author: Shafin.
    """
    
    if message == "":
        return ""
    
    compressed = []
    count = 1
    for index in range(1, len(message)):
        if message[index] == message[index - 1]:
            count += 1
        else:
            compressed.append(
                str(count) + ":" + message[index - 1]
            )
            count = 1

    compressed.append(
        str(count) + ":" + message[-1]
    )

    return ";".join(compressed)
    
def decompress_message(compressed_message):
    """Restores a compressed message to its original form.

    Args:
        compressed_message: The compressed message that will be restored.

    Returns:
        The original message as a string.

    Primary author: Shafin.
    """

    if compressed_message == "":
        return ""

    message = ""
    parts = compressed_message.split(";")

    for part in parts:
        count, character = part.split(":", 1)
        message += character * int(count)

    return message

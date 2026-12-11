def create_secret_file(message, filename="secret.txt"):
    """
    """
    
    if not message.strip():
        raise ValueError("The hidden message cannot be empty.")

    with open(filename, "w", encoding="utf-8") as file:
        file.write(message)
        
    return filename

def load_secret_file(filename):
    """
    """
    
    try:
        with open(filename, "r", encoding="utf-8") as file:
            message = file.read()
            
        if not message:
            raise ValueError("The hidden messgae file is empty.")
        
        return message
    
    except FileNotFoundError:
        raise ValueError("The Hidden message file not found.")
    
def compress_message(message):
    if message == "":
        return ""
    
    compressed = []
    count = 1
    for index in range(1, len(message)):
        if message [index] == message[index - 1]:
            count += 1
        else:
            compressed.append(
                str(count) + ":" + message[index - 1]
            )
            count =1 
        
        compressed.append(
            str (count) + ":" + message[-1]
        )
        
        return ";".join(compressed)
    
def decompress_message(compressed_message):

    if compressed_message == "":
        return ""

    message = ""
    parts = compressed_message.split(";")

    for part in parts:
        count, character = part.split(":", 1)
        message += character * int(count)

    return message

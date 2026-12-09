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
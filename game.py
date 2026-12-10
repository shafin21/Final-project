from shafin import create_secret_file
from Abraham import hex_to_binary, decode_hex_message
from francisca import (
    evaluate_guess,
    format_feedback,
    rank_attempts,
    find_possible_keys
    
)
from hatim import (
    validate_hex,
    generate_hint
)

class ReadMyMindGame:
    def __init__(self, secret_hex, message, max_attempts, filename):
        self.secret_hex = secret_hex
        self.message = message
        self.max_attempts = max_attempts
        self.filename = filename
        
        self.attempts = 0
        self.score = 0
        self.finsihed = False
        self.won = False
        
        self.guess_history = []
        self.feedback_history = []
        self.attempt_history = []
        
        create_secret_file(message, filename) 
        
        
    def __str__(self):
        """Displays the current game status.

        Primary author: Group integration.
        Technique: Magic methods.
        """
        return (
            f"Attempts: {self.attempts}/{self.max_attempts}\n"
            f"Score: {self.score}"
        )

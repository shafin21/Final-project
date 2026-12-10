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
def play_turn(self, user_guess):
        if self.finished:
            raise ValueError("This game has already finished.")

        if not validate_hex(user_guess, len(self.secret_hex)):
            raise ValueError(
                f"Enter exactly {len(self.secret_hex)} "
                "valid hexadecimal digits."
            )

        user_guess = user_guess.upper()

        feedback = evaluate_guess(
            user_guess,
            self.secret_hex
        )

        self.attempts += 1

        points = (
            feedback["exact"] * 10
            + feedback["misplaced"] * 5
        )

        self.score += points

        self.guess_history.append(user_guess)
        self.feedback_history.append(feedback)

        self.attempt_history.append({
            "guess": user_guess,
            "exact": feedback["exact"],
            "misplaced": feedback["misplaced"],
            "score": points
        })

        possible_keys = find_possible_keys(
            self.guess_history,
            self.feedback_history
        )

        feedback_message = format_feedback(feedback)

        hint = None

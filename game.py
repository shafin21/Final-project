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

        if self.attempts == 2:
            hint = generate_hint(self.secret_hex)

        decoded_message = None

        if feedback["exact"] == len(self.secret_hex):
            self.won = True
            self.finished = True

            decoded_message = decode_hex_message(
                user_guess,
                self.secret_key,
                self.filename
            )

        elif self.attempts >= self.max_attempts:
            self.finished = True

        return {
            "feedback": feedback_message,
            "possible_count": len(possible_keys),
            "hint": hint,
            "won": self.won,
            "finished": self.finished,
            "message": decoded_message
        }

def get_ranked_attempts(self):
        """Returns the player's guesses ranked by score.

        Primary author: Group integration.
        Technique: None.
        """
        return rank_attempts(self.attempt_history)

        print("Your attempts ranked by score:")

        ranked_attempts = game.get_ranked_attempts()

        for attempt in ranked_attempts:
            print(
                f"Guess: {attempt['guess']} | "
                f"Score: {attempt['score']}"
            )

        play_again = input(
            "\nWould you like to play again? (yes/no): "
        ).strip().lower()

        while play_again not in ["yes", "no"]:
            play_again = input(
                "Please enter yes or no: "
            ).strip().lower()

    print("\nThanks for playing Read My Mind!")


if __name__ == "__main__":
    main()


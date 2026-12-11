from shafin import create_secret_file
from Abraham import encrypt_message, decode_hex_message
from francisca import (
    evaluate_guess,
    format_feedback,
    rank_attempts,
    find_possible_keys
)
from hatim import (
    validate_hex,
    generate_hint,
    generate_smart_hint
)


class ReadMyMindGame:
    """Controls the Read My Mind hexadecimal guessing game.

    Primary author: Group integration.

    Attributes:
        secret_hex (str): the key the player is trying to guess.
        max_attempts (int): how many guesses the player gets.
        filename (str): path to the file holding the hidden message.
        attempts (int): guesses used so far.
        score (int): points earned so far.
        finished (bool): whether the game is over.
        won (bool): whether the player guessed the key.
        guess_history (list of str): every valid guess, in order.
        feedback_history (list of dict): the feedback for each guess.
        attempt_history (list of dict): each guess with its score.
        possible_keys (list of str): keys still consistent with feedback.
        hinted_positions (set of int): positions already revealed.
    """

    def __init__(self, secret_hex, message, max_attempts, filename):
        """Sets up the game and saves the encrypted hidden message.

        Primary author: Group integration.
        """
        self.secret_hex = secret_hex.upper()
        self.max_attempts = max_attempts
        self.filename = filename

        self.attempts = 0
        self.score = 0
        self.finished = False
        self.won = False

        self.guess_history = []
        self.feedback_history = []
        self.attempt_history = []
        self.possible_keys = []

        self.hinted_positions = set()

        encrypted_message = encrypt_message(message, self.secret_hex)

        create_secret_file(encrypted_message, filename)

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
        """Processes a guess and updates the game information.

        Primary author: Group integration.
        """
        if self.finished:
            raise ValueError("This game has already finished.")

        if not validate_hex(user_guess, len(self.secret_hex)):
            raise ValueError(
                f"Enter exactly {len(self.secret_hex)} "
                "valid hexadecimal digits."
            )

        user_guess = user_guess.upper()

        feedback = evaluate_guess(user_guess, self.secret_hex)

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

        self.possible_keys = find_possible_keys(
            self.guess_history,
            self.feedback_history
        )

        feedback_message = format_feedback(feedback)

        hint = None

        if self.attempts == 2:
            hint = generate_hint(self.secret_hex)

            self.hinted_positions.add(0)
            self.hinted_positions.add(len(self.secret_hex) - 1)

        elif self.attempts == 4:
            hint, position = generate_smart_hint(
                self.possible_keys,
                self.secret_hex,
                self.hinted_positions
            )

            if position is not None:
                self.hinted_positions.add(position)

        decoded_message = None

        if feedback["exact"] == len(self.secret_hex):
            self.won = True
            self.finished = True

            decoded_message = decode_hex_message(
                user_guess,
                self.secret_hex,
                self.filename
            )

        elif self.attempts >= self.max_attempts:
            self.finished = True

        return {
            "feedback": feedback_message,
            "possible_count": len(self.possible_keys),
            "hint": hint,
            "won": self.won,
            "finished": self.finished,
            "message": decoded_message
        }

    def get_ranked_attempts(self):
        """Returns the player's guesses ranked by score.

        Primary author: Group integration.
        """
        return rank_attempts(self.attempt_history)
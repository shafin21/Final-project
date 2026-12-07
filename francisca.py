def evaluate_guess(user_guesses, target_value):
    """Evaluate user guesses against a secret value and return the outcome.

    Args:
        user_guesses (list): Guesses entered by the user as strings.
        target_value (str): The secret message or value to compare against.

    Returns:
        str: A message indicating whether the user guessed correctly or
            triggered a specific game outcome or error message.
    """

    if user_guesses[-1] == target_value:
        return "Correct! You read my mind!"

    elif len(user_guesses) >= 3:
        return "Game over! You ran out of attempts."

    else:
        return "You did not guess the secret value."


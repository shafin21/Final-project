def evaluate_guess(user_guess, target_value):
    """Counts exact and misplaced hexadecimal digits.

    Primary author: Francisca.
    Technique: Original feedback calculation algorithm.
    """
    exact = 0
    remaining_guess = []
    remaining_target = []

    for index in range(len(target_value)):
        if user_guess[index] == target_value[index]:
            exact += 1
        else:
            remaining_guess.append(user_guess[index])
            remaining_target.append(target_value[index])

    misplaced = 0

    for character in remaining_guess:
        if character in remaining_target:
            misplaced += 1
            remaining_target.remove(character)

    return {
        "exact": exact,
        "misplaced": misplaced
    }


def format_feedback(feedback):
    """Formats the guess results into readable feedback.

    Primary author: Francisca.
    Technique: F-strings containing expressions.
    """
    exact = feedback["exact"]
    misplaced = feedback["misplaced"]

    return (
        f"Correct digits in the correct position: {exact}\n"
        f"Correct digits in the wrong position: {misplaced}"
    )


def rank_attempts(attempt_history):
    """Ranks guesses from highest score to lowest score.

    Primary author: Francisca.
    Technique: Key function with sorted().
    """
    ranked_attempts = sorted(
        attempt_history,
        key=lambda attempt: attempt["score"],
        reverse=True
    )

    return ranked_attempts


def find_possible_keys(guess_history, feedback_history):
    """Finds possible keys that match all previous feedback.

    Primary author: Francisca.
    Technique: Original search algorithm.

    The function generates possible hexadecimal keys and removes
    candidates that do not match the player's previous guesses.
    """
    if not guess_history:
        return []

    key_length = len(guess_history[0])
    possible_keys = []

    total_combinations = 16 ** key_length

    for number in range(total_combinations):
        candidate = format(number, f"0{key_length}X")

        matches_history = True

        for index, guess in enumerate(guess_history):
            candidate_feedback = evaluate_guess(
                guess,
                candidate
            )

            if candidate_feedback != feedback_history[index]:
                matches_history = False
                break

        if matches_history:
            possible_keys.append(candidate)

    return possible_keys


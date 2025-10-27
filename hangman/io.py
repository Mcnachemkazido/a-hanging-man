from hangman.game import is_won ,render_summary ,render_display

def prompt_guess() -> str:
    user_input = input("תנחש אות")
    return user_input

def print_status(state: dict) -> None:
    print(f"display: {render_display(state)} , "
          f" guessed: {state["guessed"]},"
          f" Guessing what's left: {state["max_tries"] - state["wrong_guesses"]}")


def print_result(state: dict) -> None:
    print(f"is_won: {is_won(state)}, {render_summary(state)}")


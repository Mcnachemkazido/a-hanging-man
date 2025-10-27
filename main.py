from data.data import words
from hangman.words import *
from hangman.game import *
from hangman.io import *

if __name__ == "__main__":

    def play(words: list[str], max_tries: int = 6) -> None:
        secret_word =  choose_secret_word(words)
        dict_state = init_state( secret_word,max_tries)
        while not (is_lost(dict_state) or is_won(dict_state)):
            print_status(dict_state)
            letter = prompt_guess()
            if validate_guess(letter,dict_state["guessed"])[0]:
                were_you_right = apply_guess(dict_state,letter)
                if were_you_right:
                    print("very good")
                else:
                    print("no good")
                    dict_state["wrong_guesses"] += 1

            else:
                print(validate_guess(letter,dict_state["guessed"])[1])
        print_result(dict_state)



play(words)




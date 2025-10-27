import random

def choose_secret_word(words: list[str]) -> str:
    return words[random.randint(0,len(words)-1)]


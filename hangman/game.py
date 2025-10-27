
def init_state(secret: str, max_tries: int) -> dict:
    return  {"secret":secret,"display":["_" for i in  range(len(secret))],
             "guessed":set(),"wrong_guesses":0,"max_tries":max_tries}


def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
    if ch.isalpha() and len(ch) == 1:
        if ch not in guessed:
            guessed.add(ch)
        return True,"good"
    else:
        return False,"error"

def apply_guess(state: dict, ch: str) -> bool:
    status = False
    for i in range(len(state["secret"])):
        if state["secret"][i] == ch:
            state["display"][i] = ch
            status = True
    return status

def is_won(state: dict) -> bool:
    if state["secret"] == "".join(state["display"]):
        return True
    return False

def is_lost(state: dict) -> bool:
    if state["wrong_guesses"] >= state["max_tries"]:
        return True
    return False

def render_display(state: dict) -> str:
    return " ".join(state["display"])



def render_summary(state: dict) -> str:
    return f"secret: {state["secret"]} guessed: {state["guessed"]} "






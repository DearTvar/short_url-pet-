import string
from secrets import choice


ALPHABET: str = string.ascii_letters + string.digits

def generate_random_code() -> str:
    code = ''
    for _ in range(6):
        code += choice(ALPHABET)
    return code

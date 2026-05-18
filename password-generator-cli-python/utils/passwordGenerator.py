import random
from .wordlist import EEFLongWordList
from .constants import *

def generate_memorable_password(num_words: int, capitalize: bool) -> str:
    """
    Generate a memorable password using EFF's Long Wordlist.
    
    Args:
        num_words: Number of words to use in the password
        capitalize: Whether to capitalize the first letter of each word
    
    Returns:
        Generated memorable password
    """
    word_list_length = len(EEFLongWordList)
    password_word_list = []

    for i in range(num_words):
        word_idx = random.randint(0, word_list_length - 1)

        if capitalize:
            password_word_list.append(EEFLongWordList[word_idx].capitalize())
        else:
            password_word_list.append(EEFLongWordList[word_idx])

    return f"{MEMORABLE_PASSWORD_DEFAULT_SEPARATOR}".join(password_word_list)


def generate_random_password(length: int, options: dict) -> str:
    """
    Generate a random password.
    
    Args:
        length: Length of the password
        options: Dictionary containing options for password generation
    
    Returns:
        Generated random password
    """
    char_set = RANDOM_PASSWORD_LOWER_CHAR_SET + RANDOM_PASSWORD_UPPER_CHAR_SET
    if options["includeNumbers"]:
        char_set += RANDOM_PASSWORD_NUMBER_CHAR_SET
    if options["includeSymbols"]:
        char_set += RANDOM_PASSWORD_SYMBOL_CHAR_SET

    password = ""

    for i in range(length):
        char_idx = random.randint(0, len(char_set) - 1)
        password += char_set[char_idx]
    
    return password
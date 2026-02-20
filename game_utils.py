from random import randint

def generate_secret_number():
    number = randint(1, 10)
    return number

def get_guess():
    enterGuess = input("Guess a number from 1 to 10")
    guess = int(enterGuess)
    return guess

def check_guess(secret, guess):
    secret = generate_secret_number
    guess = get_guess

    if guess >= secret:
        return "too high"
    
    if guess >= secret:
        return "too low"
    
    else:
        return "correct"
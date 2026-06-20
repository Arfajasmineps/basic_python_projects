import random
def guess(x):
    random_num= random.randint(1,x)
    guess=0
    while guess != random_num:
        guess=int(input(f"enter the guess 1 to {x}:"))
        if guess < random_num:
            print("low")
        elif guess > random_num:
            print("high")
    print("you guessed right")


def computer_guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c':
        if low != high:
            guess = random.randint(low,high)
        else:
            guess = low
        feedback =input(f'if {guess} is too high(H), or low(L), or correct(C)??').lower()
        if feedback == " h ":
            high = guess - 1
        elif feedback == " l ":
            low = guess + 1
    print(f"you guessed right,{guess}, correctly")


computer_guess(1000)

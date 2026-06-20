import random
import string
from words import words


def get_valid_word(words):
    word = random.choice(words)
    while "_" in word or " " in word:
        word = random.choice(words)
    return word


def hangman():
    word = get_valid_word(words)
    word_letters= set(word)
    alphabet = set(string.ascii_lowercase)
    used_letters = set()

    lives = 6


    while len(word_letters) > 0 and lives > 0:
        print("you have" , lives,"lives left and you have these letters:"," ".join(used_letters))

        word_list = [letter if letter in used_letters else "-" for letter in word]
        print("current word"," ".join(word_list))

        user_letter=input("Enter your letter:")
        if user_letter in alphabet - used_letters:
            used_letters.add(user_letter)

            if user_letter in word_letters:
                word_letters.remove(user_letter)
            else:
                lives = lives - 1
                print("letter is not in the word")

        elif user_letter in used_letters:
            print("you already used this character. try again!!!!")
        else:
            print("invalid character, try again!!!!")


    if lives == 0:
        print("you died, sorry. the word was",word)
    else:
        print("you gussed the word",word)
hangman()


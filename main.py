import art
import random

#Method I (my own solution)
EASY_LEVEL = 10
HARD_LEVEL = 6

def choose_level(user_level):
    if user_level == "easy":
        return EASY_LEVEL
    else:
        return HARD_LEVEL

def game():
    print("Welcome to Number Guessing Game.")
    print(art.logo)
    print("I am guessing a number between 1 and 100.")
    num = random.randint(1, 100)

    attempts = choose_level(input("Choose a level. Type 'easy' or 'hard.\n").lower())
    print(f"You have {attempts} attempts.")

    play_game = True

    while play_game:
        user_choice = int(input("Guess a number:\n"))
        if user_choice == num and attempts != 0:
            print(f"You got it! The answer was {num}")
            play_game = False
        if user_choice < num and attempts != 0:
            attempts -= 1
            print("Too low!")
            print(f"You have {attempts} attempt(s) left.")
        if user_choice > num and attempts != 0:
            attempts -= 1
            print("Too high!")
            print(f"You have {attempts} attempt(s) left.")
        if attempts == 0:
            print("You run out of guesses. Refresh the page to run again.")
            print(f"The actual number was {num}")
            play_game = False

game()

# Method II (from the course content)

# EASY_LEVEL = 10
# HARD_LEVEL = 5
#
# def check_answer(user_input, actual_answer, turn):
#     if user_input == actual_answer:
#         print(f"You got it! The answer was {actual_answer}")
#     elif user_input < actual_answer:
#         print("Too low!")
#         return turn -1
#     elif user_input > actual_answer:
#         print("Too high!")
#         return turn - 1
#     return None
#
#
# def set_difficulty():
#     user_choice = input("Choose the difficulty level. 'Easy or 'Hard:\n").lower()
#     if user_choice == "easy":
#         return EASY_LEVEL
#     else:
#         return HARD_LEVEL
#
# def game():
#     print(art.logo)
#     print("Welcome to Number Guessing Game")
#     print("I am guessing a number between 1 and 100.")
#     answer = random.randint(1, 100)
#
#     turn = set_difficulty()
#
#     guess = 0
#     while guess != answer:
#         print(f"You have {turn} attempts left.")
#         guess = int(input("Guess the number:\n"))
#         turn = check_answer(guess, answer, turn)
#
#         if turn == 0:
#             print(f"You have run out of guesses! The number was {answer}")
#             print("Refresh the page to start again.")
#             return
#         elif guess != answer:
#             print("Guess again.")
#
# game()
import random

user_number: int = None
guessed_number: int = None

guessed_number = random.randint(1,10)

user_number = input("Enter the number to check if you have guessed the right number: ")

if user_number == guessed_number:
    print("You have guessed the right number:", guessed_number)
else:
    print("you have guessed the wrong number, the guessed number is ", guessed_number)
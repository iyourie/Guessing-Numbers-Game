# user types a number and a difficulty level
# the program generates a random number based on the difficulty level
# and checks if the user's number matches the generated number
# the program can't accepted any other difficulty level than the ones specified
# the program can't accepted any other input for the user's number than an integer
# so the program will repeat iteslf until the user inputs a valid difficulty level and a valid number
# the user won't lose immediately if they guess wrong, they are given infinite tries, but each one is counted
# the program  counts how many tries the user has made until getting the right number
# if the user guesses correctly, it prints a congratulatory message
# if not, it reveals the correct number
# ______________________________________________________________________________________________________________
import random

user_input = input(
    "Chose your diffeculty level. easy, medium, hard, superstar: ")
input_condition = True
while input_condition:
    if user_input == "easy":
        random_number = random.randint(1, 10)
        input_condition = False
    elif user_input == "medium":
        random_number = random.randint(1, 50)
        input_condition = False
    elif user_input == "hard":
        random_number = random.randint(1, 100)
        input_condition = False
    elif user_input == "superstar":
        random_number = random.randint(1, 500)
        input_condition = False
    else:
        user_input = input(
            "Invalid difficulty level. Please choose from easy, medium, hard, or superstar: ")


user_number = input("Please enter a number: ")
number_condition = True
while number_condition:
    try:
        user_number = int(user_number)
        number_condition = False
    except ValueError:
        user_number = input("Invalid input. Please enter an integer: ")


tries = 0
condition = True
while condition:

    if user_number == random_number:
        print("Congratulations! You guessed the number correctly.")
        condition = False
        tries += 1
        if tries == 1:
            print("you tried one time. well done!")
        else:
            print(f"you tried {tries} times. ")
    elif user_number < random_number:
        print("your predict is small. go up")
        user_number = int(input("Try again: "))
        tries += 1
    elif user_number > random_number:
        print("your predict is big. go down")
        user_number = int(input("Try again: "))
        tries += 1

import random
##a = input("Enter your name: ")
##b = input("Enter your age: ")
##print(f"Hello, {a} ! You are {b} years old.")




## all data type casting should be explored for tommorow 
## all the data data types should be explored for tommorow
"""
first_name = "Nishan"
last_name = "pun"
version = "3.14"
PI = 3.14159
is_active = True

print(type(PI))
print(type(is_active))
print(type(first_name))

new_version = float(version)
print(type(new_version))

new_version = int(new_version)
print(type(new_version))


num_1 = 1
num_2 = 20
num_3 = 100

addition_1 = num_1 + num_2 + num_3
subtraction_1 = num_3 - num_2 - num_1
multiplication_1 = num_1 * num_2 * num_3
division = num_3 / num_2 / num_1

print(f"Sum of {num_1}, {num_2} and {num_3} is: {addition_1}")
print(f"Subtraction of {num_1}, {num_2} and {num_3} is: {subtraction_1}")
print(f"Multiplication of {num_1}, {num_2} and {num_3} is: {multiplication_1}")
print(f"Division of {num_1}, {num_2} and {num_3} is: {division}")

while True:
    choice = input("do you wanto to play the game of dice rolling? (yes/no): ")   
    if choice == "yes" or choice == "YES" or choice == "Yes" or choice == "y" or choice == "Y":
        print("rolling the dice...")  
        dice_1 = random.randint(1, 6)
        dice_2 = random.randint(1, 6)
        print(f"{dice_1}, {dice_2}")
        print("dice has been rolled!")
    elif choice == "no" or choice == "NO" or choice == "No" or choice == "n" or choice == "N":
        print("Thank you for playing the game of dice rolling!")
        break
    else:
        print("Invalid input. Please enter 'yes' or 'no'.") 
"""
number_to_guess = random.randint(1,100)

while True:
    try:
        guess = int(input("Guess the number between 1 - 100:"))

        if guess < number_to_guess:
            print("your guess is too low. Try again!")
        elif guess > number_to_guess:
            print("your guess is too high. Try again!")
        else:
            print("Congratulations! You guessed the number correctly.")
            break
    except ValueError:
        print("Invalid input. Please enter a valid number between 1 and 100.")
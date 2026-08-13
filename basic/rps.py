
import random
"""
emojis = {'r': '✊', 'p': '✋', 's': '✌️'}
choices = ('r', 'p', 's')

while True:
    user_choice = input('Rock, paper, or scissors? (r/p/s): ').lower()

    if user_choice not in choices:
        print("Invalid choice. Please choose 'r', 'p', or 's'.")
        continue

    computer_choice = random.choice(choices)

    print(f"you chose{emojis[user_choice]}")
    print(f"computer chose{emojis[computer_choice]}")

    if user_choice == computer_choice:
        print("tie")
    elif((user_choice == 'r' and computer_choice == 's') or
         (user_choice == 'p' and computer_choice == 'r') or
         (user_choice == 's' and computer_choice == 'p')):
        print("you win!")
    else:
        print("computer wins!")

        should_continue= input('do you want to continue? (yes/no): ').lower()
        if should_continue == 'no':
            break
"""

emojis = {'r': '✊', 'p': '✋', 's': '✌️'}
choices = ('r', 'p', 's')

while True:
    user_choice = input("Rock, paper, or scissors? (r/p/s): ").lower()

    if user_choice not in choices:
        print("Invalid choice. Please choose 'r', 'p', or 's'.")
        continue

    computer_choice = random.choice(choices)

    print(f"you choose {emojis[user_choice]}")
    print(f"computer choose {emojis[computer_choice]}")

    if user_choice == computer_choice:
        print("tie")
    elif ((user_choice == 'r' and computer_choice == 's') or
          (user_choice == 'p' and computer_choice == 'r') or
          (user_choice == 's' and computer_choice == 'p')):
        print("you win!")
    else:
        print("computer wins!")

        should_continue = input("  do you want to continue? (yes/no): ").lower()
        if should_continue == 'no':
            print("Thanks for playing!")
            break
    
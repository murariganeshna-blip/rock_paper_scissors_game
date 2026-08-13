import random

emojis = {"r": "🪨", "s": "✂️", "p": "🗒️"}
choices = ("r", "p", "s")
user_wins=[0]
computer_wins=[0]

while True:
    choice_user = input("Rock, paper, or scissors? (r/p/s): ").lower()
    if choice_user not in choices:
        print("Invalid choice please try again")
        continue

    comp_choice = random.choice(choices)

    print(f"You chose {emojis[choice_user]}")
    print(f"Computer chose {emojis[comp_choice]}")

    if choice_user == comp_choice:
        print("Tie")
    elif ( (choice_user == "r" and comp_choice == "s") or 
          (choice_user == "s" and comp_choice == "p") or 
          (choice_user == "p" and comp_choice == "r")):
        print("You won")
        user_wins[0]+=1
    else:
        print("you lost")
        computer_wins[0]+=1
    print(f"Computer wins:{computer_wins}"
          f"Your  wins:{user_wins}")

    should_continue = input("Continue? (y/n): ").lower()
    if should_continue == "n":
        break

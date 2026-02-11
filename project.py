import random 
python = random.choice([1, -1, 0])

you = int(input("enter your choice (1 for rock, -1 for paper, 0 for scissors): "))
choices = {1: "rock", -1: "paper", 0: "scissors"}
python_choice = choices[python]
your_choice = choices[you]

print(f"you chose {your_choice} and python chose {python_choice}")

if python == you:
    print("draw")
elif python_choice == "rock" and your_choice == "paper":
    print("user wins")
elif python_choice == "paper" and your_choice == "scissors":
    print("user wins")
elif python_choice == "scissors" and your_choice == "rock":
    print("user wins")
else:
    print("computer wins")
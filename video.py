#  ΠΕΤΡΑ ΨΑΛΙΔΙ ΧΑΡΤΙ

import random

options = ("rock","paper","scissors")

running = True

while running:
    player = None
    while player not in options:
     player = input("choose from these options (rock,paper,scissors): ").lower()
    computer = random.choice(options)
    if player == "rock" and computer == "scissors":
        print("You won!") 
    elif player == "paper" and computer == " rock":
        print("You won!") 
    elif player == "scissors" and computer == "paper":
        print("You won!") 
    elif player == computer:
        print("Its a tie!")
    else:
        print("You lost :(")
    if input("You want to play again (y/n)? ").lower() != "y":
        running = False
print("Thank you for playing :)")


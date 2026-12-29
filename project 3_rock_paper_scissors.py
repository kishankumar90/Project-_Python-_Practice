# Rock_Paper_Scissors_Game

import random

choices=["rock","paper","scissors"]

user =input ("enter your choice(rock,paper,scissors) : ").lower()
computer = random.choice(choices)

print("your choice :", user)
print("computer choice :", computer )

if user not in choices :
    print("invalid choice! please select rock, paper or scissors.")
elif user == computer:
    print("it is a draw")
elif(user == "rock" and computer=="scissors") or \
    (user == "paper" and computer == "rock") or\
    (user == "scissors" and computer== "paper") :
    print ("congratulations you win! ")
else:
    print("computer wins!")
    

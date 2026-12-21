import random

choices=["rock","paper","scissors"]

user=input("enter rock,paper or scissors:")

computer=random.choice(choices)

print("you choose:",user)
print("computer choose:",computer)

if user==computer:
    print("it's a TIE")

elif (user=="rock" and computer=="scissors") or \
     (user=="scissors" and computer=="paper") or \
     (user=="paper" and computer=="rock"):
    print("YOU WIN!!")

else:
    print("COMPUTER WINS!!")
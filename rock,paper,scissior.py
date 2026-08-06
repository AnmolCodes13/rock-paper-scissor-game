import random

you = input("Enter rock, paper or scissor : ")
print("you choose : ",you)
item = ['rock','paper','scissor']
computer = random.choice(item)
print("computer choose : ",computer)

if you == computer:
    print('its tie both have ',you)
elif you=="paper" and computer=="rock" or you=="rock" and computer=="scissor" or you=="scissor" and computer=="paper":
    print("you win")
elif you in item:
    print('computer win you loss')
else:
    print("invalid input")
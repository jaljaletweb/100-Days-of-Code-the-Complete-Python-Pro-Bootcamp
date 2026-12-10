rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random

game = [rock, paper, scissors]

player_1 = int(input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors\n"))
result= ""

if 2 >= player_1 >= 0:
    player_2 = random.randint(0, 2)

    if player_1 == player_2:
        result = "Draw!"
    elif (player_1 == 0 and player_2 == 2) or (player_1 == 2 and player_2 == 1) or (player_1 == 1 and player_2 == 0):
        result = "You Win!"
    else:
        result = "You Lose!"

    print(game[player_1])
    print("Computer chose")
    print(game[player_2])
    print(result)
else:
    print("Error. Wrong choose. Please try again!")

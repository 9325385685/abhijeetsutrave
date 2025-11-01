import random
content = ["rock","paper","scissor"]

player_1 = 0
player_2 = 0
tie = 0

for p in range(1,4):
    print(f"---------------------------level {p}---------------------------")
    player1 = input("Enter the word using (rock,paper,scissor) : ").lower()
    player2 = random.choice(content)
    print(f"Player 1 Choice : {player1} ")
    print(f"Player 2 Choice : {player2} ")

    if player1 not in content:
        print("Invalid Input")

    elif (
        (player1 == "rock" and player2 == "scissor")or # rock
        (player1 == "paper" and player2 == "rock")or # paper
        (player1 == "scissor" and player2 == "paper") # scissor
    ):
        print("Player 1 is win")
        player_1=player_1 +1

    elif player1 == player2:
        print("Match Tie")
        tie = tie + 1

    else:
        print("Player 2 is win")
        player_2=player_2 +1
print(" ")

print("--------Final Result--------")

print(f"Player 1 Score is : {player_1}")
print(f"Player 2 Score is : {player_2}")
print(f"Match Tie : {tie}")

if player_1 > player_2:
    print("Congragulation !! Player 1 is win")

elif player_1 < player_2:
    print("Congragulation !! Player 2 is win")

else:
    print("--Match Tie--")
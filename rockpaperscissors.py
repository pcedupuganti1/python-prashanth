import random

print("Welcome to Rock,Paper,Scissors!")

player_score = 0 
coputer_score = 0 

end_game = False 

while end_game == False:
    user_choice = input("Enter your choice (rock, paper, scissors):").lower
    computer_choice = random.choice(["rock", "paper", "scissors"])

    if user_choice == computer_choice:
        print("TIE")
    elif (user_choice == "rock" and computer_choice == "scissors"):
        print("PLAYER WINS")
        player_score = player_score + 1

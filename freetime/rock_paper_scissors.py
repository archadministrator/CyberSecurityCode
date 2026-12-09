import random

playerChoice = input("Rock, Paper or Scissors?: ").strip().lower()
choiceList = ["rock", "paper", "scissors"]
computerChoice = choiceList[random.randint(0, 2)]

if playerChoice == computerChoice: 
    result = "Draw!"
elif playerChoice == "Rock": 
    if computerChoice == "Paper":
        result = "You Lose!"
    else:
        result = "You Win"
elif playerChoice == "Paper":
    if computerChoice == "Scissors":
        result = "You Lose!"
    else:
        result = "You Win!"
else:
    if computerChoice == "Rock":
        result = "You Lose!"
    else:
        result = "You Win!"
print(f"You choose {playerChoice}, Computer chooses {computerChoice}. {result}")
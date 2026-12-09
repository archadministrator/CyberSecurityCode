from numpy import random
import json 


target = random.randint(1, 100)
guess_num = 0
guess_turn = []

while guess_num != target:
    guess_num = int(input("Guess a number between 1 and 100: ").strip())
    if guess_num < target: 
        print("Higher")
    elif guess_num > target:
        print("Lower")
print(f"Nice bro! Target is {target}. Best score")


PATH = "D:/code/CyberSecurityCode/freetime/score_data.json"
def load_data():
    with open(PATH, 'r') as f:
        data = json.load(f)
    print(data)

load_data()
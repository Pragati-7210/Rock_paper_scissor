
import random
import json
import os 

state_file = "game_state.json"

choices =['rock' , 'scissor' ,'paper']

def load_game():
        if os.path.exists(state_file):
            resume = input("Do you want to resume the game ? yes or no").lower()
            if resume == "yes":
                with open(state_file,"r") as f:
                    data = json.load(f)
                    return data
        return {"you": 0 , "opponent": 0 , "round_num": 0}
                
def save_game(state):
    with open(state_file,'w') as f:
        json.dump(state,f)
while True:
    state = load_game()
    you = state["you"]
    opponent = state["opponent"]
    round_num = state["round_num"]

    print(f"\nResuming game . . Round {round_num+1} starts !")

    while round_num <= 4:
        your_weapon = input("\nEnter your weapon: ")
        computer = random.choice(choices)
        print(f"Opponent: {computer}")
        if your_weapon not in choices:
            print("Invalid choice! Pick rock , paper or  scissor")
            continue
        elif your_weapon == "rock" and computer == "scissor":
            you+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == "scissor" and computer == "rock":
            opponent+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == "scissor" and computer == "paper":
            you+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == "paper" and computer == "scissor":
            opponent+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == "paper" and computer == "rock":
            you+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == "rock" and computer == "paper":
            opponent+=1
            print(f"You:{you} Computer: {opponent}")
        elif your_weapon == computer:
            print("Its a tie this round !")
        round_num+=1
        
        save_game({"you":you , "opponent": opponent, "round_num":round_num})

    print("\nTotal Score\n")
    print(f"You : {you} Opponent : {opponent}")
    if you > opponent :
        print("Congrats !")
    elif opponent > you :
        print("Better luck next time !")
    else:
        print("Its a tie!")

    if os.path.exists(state_file):
        os.remove(state_file)

    user = input("\nDo you want to start a new game ?(yes/no)").lower()
    if user == "yes":
        print("welcome again")
        continue
    else:
        print("Hope we see you again!")
        break




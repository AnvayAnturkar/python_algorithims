import random

moves = ["rock", "paper", "scissors"]
history = []
ai_memory = {"rock": 0, "paper": 0, "scissors": 0}

def predict_next_move():
    if not history:
        return random.choice(moves)
    # Predict the player's most common move
    most_common = max(ai_memory, key=ai_memory.get)
    # AI plays the move that beats the predicted move
    if most_common == "rock":
        return "paper"
    elif most_common == "paper":
        return "scissors"
    elif most_common == "scissors":
        return "rock"

def decide_winner(player, ai):
    if player == ai:
        return "Draw!"
    elif (player == "rock" and ai == "scissors") or \
         (player == "paper" and ai == "rock") or \
         (player == "scissors" and ai == "paper"):
        return "You win!"
    else:
        return "AI wins!"

print("Let's play Rock, Paper, Scissors!")
print("Type 'quit' to stop.\n")

while True:
    player_move = input("Your move (rock/paper/scissors): ").lower()
    
    if player_move == "quit":
        print("Thanks for playing!")
        break

    if player_move not in moves:
        print("Invalid move. Try again.")
        continue

    # Track player history
    history.append(player_move)
    ai_memory[player_move] += 1

    ai_move = predict_next_move()
    print(f"AI chose: {ai_move}")
    result = decide_winner(player_move, ai_move)
    print(result + "\n")
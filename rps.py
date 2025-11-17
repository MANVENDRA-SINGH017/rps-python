import random

# WINNING PATTERNS (ONLY 3 OPTIONS NOW)
win = [
    ("scissors", "paper"),   # Scissors cuts paper
    ("paper", "rock"),       # Paper covers rock
    ("rock", "scissors")     # Rock crushes scissors
]

# REASONS FOR WINNING
reasons = {
    ("scissors", "paper"): "Scissors cuts paper",
    ("paper", "rock"): "Paper covers rock",
    ("rock", "scissors"): "Rock crushes scissors"
}

print("There are 6 rounds.")
print("You are playing against Computron.")
print("Enter: scissors, paper, or rock.")
print("Good luck!\n")

choices = ["scissors", "paper", "rock"]

count = 0
playerPoints = 0
computerPoints = 0

while count < 6:
    player = input("What is your move? ").lower()

    # CHECK VALID INPUT
    if player not in choices:
        print("Invalid response! Computron Wins!\n")
        computerPoints += 1
        count += 1
        continue

    # COMPUTER CHOICE
    computer = random.choice(choices)
    print(f"Computron chose: {computer}")

    # DRAW
    if player == computer:
        print("Draw! Both get 1 point.\n")
        playerPoints += 1
        computerPoints += 1

    else:
        pair = (player, computer)
        reverse_pair = (computer, player)

        # PLAYER WINS
        if pair in win:
            print(reasons[pair])
            print("You Won!\n")
            playerPoints += 1

        # COMPUTER WINS
        else:
            print(reasons[reverse_pair])
            print("Computron Wins!\n")
            computerPoints += 1

    count += 1

# FINAL RESULT
print("Final Score:")
print(f"You: {playerPoints}  |  Computron: {computerPoints}\n")

if playerPoints > computerPoints:
    print("You are the champion! 🏆")
elif playerPoints == computerPoints:
    print("You are both champions!! 🏆🏆")
else:
    print("Computron is the champion! 💻 Try Again!")
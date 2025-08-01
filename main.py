# 🎲 Import random module for making computer choices

import random

# 🏁 Start the game

print("Rock-Paper-Scissors Game!")
play_again = 'y'

# 📌 Main game loop

while play_again == 'y':
  player_score = 0
  computer_score = 0
  rounds = int(input("How many rounds? "))

# 📃 Inside the loop, define variables to store scores and round information    

  

# ➰ Use a nested loop for each round. Validate inputs as well.
# Print scores at the end of round.

  for round_num in range(1, rounds + 1):
    print(f"\nRound {round_num}")
    player = input("(r)ock, (p)aper, (s)cissors? ").lower()
    while player not in ['r', 'p', 's']:
        player = input("Invalid! Choose r/p/s: ").lower()

    computer = random.choice(['r', 'p', 's'])
    print(f"Computer chose: {computer}")

# 📔 Inside the appropriate loop (inner or outer), make decision on winner

    if player == computer:
      print("Tie!")
    elif (player == 'r' and computer == 's') or (player == 'p' and computer == 'r') or (player == 's' and computer == 'p'):
      print("You win this round!")
      player_score += 1
    else:
      print("Computer wins this round!")
      computer_score += 1

    print(f"Score: You {player_score} - {computer_score} Computer")
    
# show final result

    print("\nGame Over!")
    if player_score > computer_score:
        print("You win the game! 🎉")
    elif computer_score > player_score:
        print("Computer wins! 😢")
    else:
        print("It's a tie! 🤝")

# ❓ Inside the appropriate loop, Ask to play again

play_again = input("\nPlay again? (y/n): ").lower()
while play_again not in ['y', 'n']:
      play_again = input("Invalid! Type 'y' or 'n': ").lower()

print("Thanks for playing! 👋")
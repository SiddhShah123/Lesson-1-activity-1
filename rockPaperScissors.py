import random

Options = ["rock", "paper", "scissors"]
name = input("Enter your name : ")
print(f"Hey",name,"! This is Rock Paper Scissors. ")
print("Rules are : ")
print("Rock beats Scissors , but Rock loses to Paper.")
print("Paper beats Rock , but Paper loses to Scissors.")
print("Scissors beats Paper , but Scissors loses to Rock.")
def game():
    while True:
        player_move = input("\nEnter your choice (Rock/Paper/Scissors): ").lower()
        ai_answer = random.choice(Options)

        print(f"AI chose: {ai_answer}")

        if player_move == "rock":
            if ai_answer == "rock":
                print("Draw!")
            elif ai_answer == "paper":
                print("AI won!")
            else:
                print("You won!")

        elif player_move == "paper":
            if ai_answer == "paper":
                print("Draw!")
            elif ai_answer == "scissors":
                print("AI won!")
            else:
                print("You won!")

        elif player_move == "scissors":
            if ai_answer == "scissors":
                print("Draw!")
            elif ai_answer == "rock":
                print("AI won!")
            else:
                print("You won!")

        else:
            print("Invalid choice! Please enter Rock, Paper, or Scissors.")

        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing!")
            break

game()
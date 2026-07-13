import random
import time
from colorama import Fore, Style
from stats import update_statistics
from history import save_history

choices = {
    "1": "Rock",
    "2": "Paper",
    "3": "Scissors"
}


def loading():
    print("\nComputer is choosing", end="")
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()


def winner(player, computer):
    if player == computer:
        return "Draw"

    if (
        (player == "Rock" and computer == "Scissors") or
        (player == "Paper" and computer == "Rock") or
        (player == "Scissors" and computer == "Paper")
    ):
        return "Player"

    return "Computer"


def play_round():
    print("\nChoose your move")
    print("1. Rock")
    print("2. Paper")
    print("3. Scissors")

    while True:
        player_input = input("\nEnter choice (1-3): ")

        if player_input in choices:
            break

        print(Fore.RED + "Invalid Input! Try Again.")

    player = choices[player_input]

    loading()

    computer = random.choice(list(choices.values()))

    print(Fore.CYAN + f"\nYou       : {player}")
    print(Fore.YELLOW + f"Computer  : {computer}")

    result = winner(player, computer)

    if result == "Player":
        print(Fore.GREEN + "\nYou Win This Round!")
    elif result == "Computer":
        print(Fore.RED + "\nComputer Wins This Round!")
    else:
        print(Fore.BLUE + "\nRound Draw!")

    save_history(player, computer, result)

    return result


def play_game():

    print("\nSelect Game Mode")
    print("1. Best of 3")
    print("2. Best of 5")

    while True:

        mode = input("\nEnter choice: ")

        if mode == "1":
            target = 2
            break

        elif mode == "2":
            target = 3
            break

        else:
            print("Invalid Choice")

    player_score = 0
    computer_score = 0
    draw = 0

    while player_score < target and computer_score < target:

        result = play_round()

        if result == "Player":
            player_score += 1

        elif result == "Computer":
            computer_score += 1

        else:
            draw += 1

        print("\n-----------------------------")
        print(Fore.GREEN + f"Player Score    : {player_score}")
        print(Fore.RED + f"Computer Score  : {computer_score}")
        print(Fore.BLUE + f"Draws           : {draw}")
        print("-----------------------------")

    if player_score > computer_score:
        print(Fore.GREEN + Style.BRIGHT + "\nCongratulations! You Won the Match.")
        match_result = "Win"
    elif player_score < computer_score:
        print(Fore.RED + Style.BRIGHT + "\nComputer Won the Match.")
        match_result = "Loss"
    else:
        print(Fore.BLUE + Style.BRIGHT + "\nThe Match Ended in a Draw.")
        match_result = "Draw"

    update_statistics(match_result)

    input("\nPress Enter to return to menu...")
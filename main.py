# ==============================
# Rock Paper Scissors Ultimate
# main.py
# ==============================

from game import play_game
from stats import show_statistics, reset_statistics
from history import show_history
from colorama import init, Fore, Style
from utils import clear_screen, print_banner
import os

# Initialize colorama
init(autoreset=True)


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def banner():
    print(Fore.CYAN + "=" * 50)
    print(Fore.YELLOW + Style.BRIGHT + "      ROCK PAPER SCISSORS ULTIMATE")
    print(Fore.CYAN + "=" * 50)


def menu():
    while True:
        clear_screen()
        print_banner()

        print(Fore.GREEN + "\n1. Play Game")
        print("2. View Statistics")
        print("3. View Match History")
        print("4. Reset Statistics")
        print("5. Exit")

        choice = input(Fore.YELLOW + "\nEnter your choice: ")

        if choice == "1":
            play_game()

        elif choice == "2":
            clear()
            banner()
            show_statistics()
            input("\nPress Enter to return...")

        elif choice == "3":
            clear()
            banner()
            show_history()
            input("\nPress Enter to return...")

        elif choice == "4":
            reset_statistics()
            input("\nPress Enter to continue...")

        elif choice == "5":
            print(Fore.CYAN + "\nThanks for playing ❤️")
            break

        else:
            print(Fore.RED + "\nInvalid choice!")
            input("Press Enter...")


if __name__ == "__main__":
    menu()
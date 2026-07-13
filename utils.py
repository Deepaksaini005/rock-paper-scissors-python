import os
import time
from colorama import Fore, Style


def clear_screen():
    """Clear terminal screen."""
    os.system("cls" if os.name == "nt" else "clear")


def loading_animation(text="Loading", seconds=2):
    """Simple loading animation."""
    print()

    for _ in range(seconds * 2):
        for dots in [".", "..", "..."]:
            print(f"\r{text}{dots}", end="", flush=True)
            time.sleep(0.3)

    print("\r" + " " * 30, end="\r")


def print_banner():
    print(Fore.CYAN + "=" * 60)
    print(Fore.YELLOW + Style.BRIGHT + "      ROCK PAPER SCISSORS ULTIMATE")
    print(Fore.CYAN + "=" * 60)


def print_rules():
    print(Fore.MAGENTA + "\nGame Rules")
    print("-" * 30)
    print("🪨 Rock beats Scissors")
    print("📄 Paper beats Rock")
    print("✂️ Scissors beats Paper")
    print("-" * 30)


def celebrate():
    print(Fore.GREEN + Style.BRIGHT)
    print("🎉 Congratulations!")
    print("🏆 You Won the Match!")
    print()


def game_over():
    print(Fore.RED + Style.BRIGHT)
    print("💀 Computer Won!")
    print("Better Luck Next Time.")
    print()


def line():
    print(Fore.CYAN + "-" * 60)


def pause():
    input("\nPress Enter to continue...")
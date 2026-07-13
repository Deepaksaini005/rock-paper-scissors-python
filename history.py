import json
import os
from datetime import datetime
from colorama import Fore

DATA_FOLDER = "data"
HISTORY_FILE = os.path.join(DATA_FOLDER, "history.json")


def create_history_file():
    """Create history file if it doesn't exist."""

    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    if not os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "w") as file:
            json.dump([], file, indent=4)


def load_history():
    create_history_file()

    with open(HISTORY_FILE, "r") as file:
        return json.load(file)


def save_history(player, computer, result):
    history = load_history()

    match = {
        "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "player": player,
        "computer": computer,
        "result": result
    }

    history.append(match)

    # Sirf latest 50 matches save honge
    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def show_history():
    history = load_history()

    if len(history) == 0:
        print(Fore.RED + "\nNo Match History Found!")
        return

    print(Fore.CYAN + "\n========== MATCH HISTORY ==========\n")

    # Last 10 matches show karo
    for i, match in enumerate(history[-10:], start=1):

        print(Fore.YELLOW + f"Match {i}")
        print(f"Date      : {match['date']}")
        print(f"You       : {match['player']}")
        print(f"Computer  : {match['computer']}")
        print(f"Result    : {match['result']}")
        print("-" * 35)
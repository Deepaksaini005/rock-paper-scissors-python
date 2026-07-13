import json
import os
from colorama import Fore

DATA_FOLDER = "data"
STATS_FILE = os.path.join(DATA_FOLDER, "stats.json")


def create_stats_file():

    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    if not os.path.exists(STATS_FILE):

        data = {
            "games": 0,
            "wins": 0,
            "losses": 0,
            "draws": 0
        }

        with open(STATS_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)


def _normalize_stats(data):
    return {
        "games": int(data.get("games", 0)),
        "wins": int(data.get("wins", 0)),
        "losses": int(data.get("losses", 0)),
        "draws": int(data.get("draws", 0)),
    }


def load_stats():

    create_stats_file()

    with open(STATS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    normalized = _normalize_stats(data)
    if normalized != data:
        save_stats(normalized)

    return normalized


def save_stats(data):

    with open(STATS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def update_statistics(result):

    data = load_stats()

    data["games"] += 1

    if result == "Win":
        data["wins"] += 1
    elif result == "Draw":
        data["draws"] += 1
    else:
        data["losses"] += 1

    save_stats(data)


def show_statistics():

    data = load_stats()

    games = data["games"]
    wins = data["wins"]
    losses = data["losses"]
    draws = data["draws"]

    if games == 0:
        win_rate = 0
    else:
        win_rate = (wins / games) * 100

    print(Fore.CYAN + "\n========= STATISTICS =========")
    print(Fore.YELLOW + f"Total Games : {games}")
    print(Fore.GREEN + f"Wins        : {wins}")
    print(Fore.RED + f"Losses      : {losses}")
    print(Fore.BLUE + f"Draws       : {draws}")
    print(Fore.MAGENTA + f"Win Rate    : {win_rate:.2f}%")
    print(Fore.CYAN + "===============================")


def reset_statistics():

    data = {
        "games": 0,
        "wins": 0,
        "losses": 0,
        "draws": 0
    }

    save_stats(data)

    print(Fore.GREEN + "\nStatistics Reset Successfully!")
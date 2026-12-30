
import psutil

GAMES = {
    "fortnite": ["FortniteClient-Win64-Shipping.exe"],
    "valorant": ["VALORANT-Win64-Shipping.exe"],
    "cs2": ["cs2.exe"],
    "minecraft": ["javaw.exe"],
}


def detect_game():
    for process in psutil.process_iter(["name"]):
        try:
            name = process.info["name"]

            if not name:
                continue

            for game, executables in GAMES.items():
                if name.lower() in [x.lower() for x in executables]:
                    return game

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return None

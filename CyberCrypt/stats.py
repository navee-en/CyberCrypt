import os

STATS_FILE = "stats.txt"

def initialize_stats():

    if not os.path.exists(STATS_FILE):

        with open(STATS_FILE, "w") as f:

            f.write("0,0,None")

def get_stats():

    initialize_stats()

    with open(STATS_FILE, "r") as f:

        data = f.read().split(",")

    return {
        "encrypted": int(data[0]),
        "decrypted": int(data[1]),
        "last_activity": data[2]
    }

def update_encryption(filename):

    stats = get_stats()

    stats["encrypted"] += 1
    stats["last_activity"] = f"Encrypted {filename}"

    save_stats(stats)

def update_decryption(filename):

    stats = get_stats()

    stats["decrypted"] += 1
    stats["last_activity"] = f"Decrypted {filename}"

    save_stats(stats)

def save_stats(stats):

    with open(STATS_FILE, "w") as f:

        f.write(
            f"{stats['encrypted']},"
            f"{stats['decrypted']},"
            f"{stats['last_activity']}"
        )
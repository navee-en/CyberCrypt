import hashlib
import json
import os

CONFIG_FILE = "config.json"

# ---------------- HASH PASSWORD ---------------- #

def hash_password(password):

    return hashlib.sha256(
        password.encode()
    ).hexdigest()

# ---------------- FIRST SETUP ---------------- #

def setup_master_password(password):

    data = {
        "master_password":
        hash_password(password)
    }

    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f)

# ---------------- VERIFY PASSWORD ---------------- #

def verify_password(password):

    if not os.path.exists(CONFIG_FILE):
        return False

    with open(CONFIG_FILE, "r") as f:
        data = json.load(f)

    return (
        data["master_password"]
        ==
        hash_password(password)
    )
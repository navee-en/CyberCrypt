import datetime

def log_action(action):

    with open(
        "activity.log",
        "a"
    ) as log:

        log.write(
            f"[{datetime.datetime.now()}] "
            f"{action}\n"
        )
import os

# Intent: caps-lock panic, one autocorrect reversal, and Grandma already
# acting on the wrong version in the family group chat.
LINE = "KEVIN, YOUR BROTHER IS IN JAIL. *YALE. WHY IS GRANDMA SENDING BAIL MONEY"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
    handle.write(LINE + "\n")

import os

LINE = "I practiced my 'morning, all!' in the mirror so well that at 9 I was sure I'd already said it on the call."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

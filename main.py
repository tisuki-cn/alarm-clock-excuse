import os
line = "I didn't snooze you — I was buffering your dreams so you wouldn't wake up mid-download."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line)
print(line)

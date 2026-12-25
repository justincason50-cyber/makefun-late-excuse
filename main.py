import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry I'm late — my neighbor's Roomba escaped again and I had to walk it home before it reached the highway.")

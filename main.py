import os

LINE = "Sambal on vanilla ice cream: the chilli wakes the cream up, the cold talks the fire down — every spoonful is a truce, and truces taste better than peace."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

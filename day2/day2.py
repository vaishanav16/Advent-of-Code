from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

f = open(BASE_DIR / "day2.txt")
instructions = f.read().strip()
#instructions = "obbvb"

colours = ["r", "v", "b", "g", "y", "o"]


distances = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}

current = "r"
distance = 0
max_dist = 0
transition = 5
for char in instructions:
    distance += distances[current][char]
    current = char

current = "r"
for i in colours:
    if instructions.count(i) > 0:
        max_dist += distances[current][i] + (instructions.count(i)-1) * 6
        current = i

print(distance)
print(max_dist)
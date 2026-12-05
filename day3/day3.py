from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

f = open(BASE_DIR / "day3.txt")
map = [line for line in f.read().splitlines()]
trees = 0
size = len(map)


for i in range(size):
    for j in range(size):
        for y in range(size):
            for x in range(1,size):               
                if j+x >= size or i+y >= size or j+x-y >= size or i+y+x >= size or i+x >= size or j-y <0 or j+x-y <0 :
                    continue
                if map[j][i] == "#" and map[j+x][i+y] == "#"and map[j+x-y][i+y+x] == "#" and map[j-y][i+x] == "#":
                    trees+=1

print(trees)
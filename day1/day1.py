from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

f = open(BASE_DIR / "day1.txt")
#print(f.read())

numbers = {}

for n in f :
    clean_number = int(n.strip())
    if clean_number in numbers:
        numbers[clean_number] += 1
    else:
        numbers[clean_number] = 1
print(numbers)

num_sorted = sorted(numbers.items(), key= lambda x:  x[1])
print(num_sorted[:3])


final = 1
for i in num_sorted[:3]:
    final *= i[0] 

print(final)
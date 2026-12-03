from pathlib import Path
import math

input_path = Path(__file__).parent / "day01.txt"
with open(input_path) as f:
    numbers = [int(line) for line in f if line.strip()]  # list comprehension, skips blank lines

# dict with K/V: ID/count
counts = {}
for n in numbers:
    counts[n] = counts.get(n, 0) + 1

top3 = sorted(counts, key=counts.get, reverse=True)[:3]
print("Top 3:", top3)
print("Result", math.prod(top3))

bottom3 = sorted(counts, key=counts.get)[:3]
print("Bottom 3:", bottom3)
print("Result", math.prod(bottom3))

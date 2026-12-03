import math;
from collections import Counter;

counts = Counter(map(int, open("./day01.txt")))

print(math.prod(k for k, _ in counts.most_common(3)))
print(math.prod(k for k, _ in counts.most_common()[-3:]))

from collections import Counter
from functools import reduce

from aoc2026.utils.readers import Linereader

testdata = Linereader("../../data/samples/day1.txt").parse()
data = Linereader("../../data/full/day1.txt").parse()


def solution_a(lines):
    lines = Counter(lines)
    highest_3 = lines.most_common(3)
    highest_3 = [int(i[0]) for i in highest_3]
    print(reduce(lambda x, y: x * y, highest_3))


solution_a(data)
solution_a(testdata)


def solution_b(lines):
    lines = Counter(lines)
    lowest_3 = []
    for _ in range(3):
        lowest = min(lines, key=lambda x: lines[x])
        lowest_3.append(int(lowest))
        del lines[lowest]
    print(reduce(lambda x, y: x * y, lowest_3))


solution_b(testdata)
solution_b(data)

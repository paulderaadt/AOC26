from aoc2026.utils.readers import Flatreader

testdata = Flatreader("../../data/samples/day2.txt").parse()
data = Flatreader("../../data/full/day2.txt").parse()


def solve_a(data):
    schema = "roygbv"
    total_traveled = 0
    position = schema[0]

    for step in data:
        if schema.index(position) < schema.index(step):
            traveled = schema.index(step) - schema.index(position)
        else:
            traveled = len(schema) - schema.index(position) + schema.index(step)
            pass

        total_traveled += traveled
        print(f"Traveled from {position} to {step} covering {traveled} and total {total_traveled}")
        position = step


solve_a(testdata)
solve_a(data)


def solve_b(data):
    scores = {key: i for i, key in enumerate("roygbv")}
    scores["r"] = 6
    data = sorted(list(data), key=lambda x: scores[x], reverse=True)
    solve_a(data)


solve_b(testdata)
solve_b(data)

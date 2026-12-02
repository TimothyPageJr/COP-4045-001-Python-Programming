
# Timothy Page
# Homework 4 - Problem 2

from p1_Page_Timothy import rnd_gen
from itertools import islice, filterfalse
from functools import reduce


# Part A
def gen_rndtup(m):
    """Generate an infinite sequence of ordered random tuples."""
    numbers = rnd_gen(1, -1)

    while True:
        a = next(numbers) % m
        b = next(numbers) % m

        yield (min(a, b), max(a, b))


def main():

    # Part A
    print("Part A:")
    print(list(islice(gen_rndtup(10), 8)))

    # Part B
    print("\nPart B:")
    tuples = filterfalse(
        lambda t: t[0] + t[1] < 6,
        gen_rndtup(10)
    )
    print(list(islice(tuples, 8)))

    # Part C
    print("\nPart C:")
    first = (x % 101 for x in rnd_gen(1, -1))
    second = (x % 101 for x in rnd_gen(2, -1))

    pairs = ((a, b) for a, b in zip(first, second) if a <= b)

    for pair in islice(pairs, 8):
        print(pair)

    # Part D
    print("\nPart D:")
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))
    divisible = filter(lambda x: x % 13 == 0, numbers)

    print(list(islice(divisible, 10)))

    # Part E
    print("\nPart E:")
    selected = filter(
        lambda t: t[0] + t[1] >= 5,
        gen_rndtup(10)
    )

    first_ten = islice(selected, 10)

    mapped = map(lambda t: (t[0], t[1]), first_ten)

    total = reduce(
        lambda x, y: (x[0] + y[0], x[1] + y[1]),
        mapped,
        (0, 0)
    )

    print(total)


if __name__ == "__main__":
    main()

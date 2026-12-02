
# Timothy Page
# Homework 4 - Problem 1

M = 2 ** 32
A = 22695477
C = 1


# Part A: Iterator class
class RndSeq:
    """Generate pseudo-random numbers using an iterator."""

    def __init__(self, x0, n):
        self.current = x0
        self.n = n
        self.count = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration

        self.current = (A * self.current + C) % M
        self.count += 1

        return self.current


# Part B: Generator function
def rnd_gen(x0, n):
    """Generate pseudo-random numbers using yield."""
    current = x0
    count = 0

    while n < 0 or count < n:
        current = (A * current + C) % M
        count += 1
        yield current


def main():
    """Demonstrate both random number generators."""

    print("Part A: Iterator Class")
    print(list(RndSeq(2, 10)))

    print("\nPart B: Generator Function")
    print(list(rnd_gen(2, 10)))


if __name__ == "__main__":
    main()

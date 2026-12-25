import argparse
import math


def solve(a, b, c):
    d = b ** 2 - 4 * a * c
    if d < 0:
        return []
    if d == 0:
        x = -b // (2 * a)
        return [x]

    sqrt_d = math.isqrt(d)
    x1 = (-b - sqrt_d) // (2 * a)
    x2 = (-b + sqrt_d) // (2 * a)
    return [x1, x2]


def sort(numbers):
    for end in range(len(numbers) - 1, 0, -1):
        changed = False
        for i in range(end):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                changed = True
        if not changed:
            break


parser = argparse.ArgumentParser()
parser.add_argument("--values", type=int, nargs="+", required=True)
parser.add_argument("--coef", type=int, required=True)
parser.add_argument("--c", type=int, required=True)
parser.add_argument("--roots", action="store_true")
args = parser.parse_args()

a = args.coef
c = args.c
counts = []
roots = []

for b in args.values:
    solutions = solve(a, b, c)
    counts.append(len(solutions))
    if args.roots:
        roots.extend(solutions)

print(*counts)

if args.roots:
    if roots:
        sort(roots)
        print(*roots)
    else:
        print("EMPTY")


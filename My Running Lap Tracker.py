import tracemalloc


def sum_formula(n):
    """Calculate total points directly using the formula n*n."""
    total = n * n
    return total, 1


def sum_running(n):
    """Keep adding lap points without storing them in a list."""
    total = 0
    steps = 0

    for k in range(1, n + 1):
        points = 2 * k - 1
        total = total + points
        steps += 1

    return total, steps


def sum_with_list(n):
    """Store every lap score in a list, then calculate the total."""
    points = []

    for k in range(1, n + 1):
        points.append(2 * k - 1)

    total = 0
    for point in points:
        total = total + point

    return total, len(points)


def peak_bytes(algorithm, n):
    """Return the maximum memory used by an algorithm."""
    tracemalloc.start()
    algorithm(n)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak


print("My Running Lap Tracker")
print("----------------------")

print("n = 4")
print("Formula total:", sum_formula(4)[0])
print("Running total:", sum_running(4)[0])
print("List total:", sum_with_list(4)[0])

print()

print("     n | Steps: Formula Running List | Peak bytes: Formula Running List")

for n in [1000, 10000, 100000]:
    steps_f = sum_formula(n)[1]
    steps_r = sum_running(n)[1]
    steps_l = sum_with_list(n)[1]

    peak_f = peak_bytes(sum_formula, n)
    peak_r = peak_bytes(sum_running, n)
    peak_l = peak_bytes(sum_with_list, n)

    print(f"{n:>8} | {steps_f:>7} {steps_r:>7} {steps_l:>5} | "
          f"{peak_f:>12} {peak_r:>7} {peak_l:>7}")

print()

print("Formula: Time O(1), Space O(1)")
print("Running Total: Time O(n), Space O(1)")
print("List: Time O(n), Space O(n)")

print()
print("Conclusion:")
print("Formula calculates points directly.")
print("Running total uses constant memory.")
print("List stores every lap score, so memory increases with n.")

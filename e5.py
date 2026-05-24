import time


def climb_recursive(n):
    if n <= 2:
        return n

    return climb_recursive(n - 1) + climb_recursive(n - 2)


def climb_iterative(n):
    if n <= 2:
        return n

    first = 1
    second = 2

    for i in range(3, n + 1):
        current = first + second
        first = second
        second = current

    return second


numbers = [10, 20, 30, 35]

for n in numbers:

    start = time.time()
    recursive_result = climb_recursive(n)
    recursive_time = time.time() - start

    start = time.time()
    iterative_result = climb_iterative(n)
    iterative_time = time.time() - start

    print("n =", n)

    print("Рекурсія:", recursive_result)
    print("Час:", recursive_time)

    print("Ітерація:", iterative_result)
    print("Час:", iterative_time)

    print()
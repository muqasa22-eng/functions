# B8
def min_max(numbers):
    smallest = numbers[0]
    largest = numbers[0]

    for num in numbers:
        if num < smallest:
            smallest = num

        if num > largest:
            largest = num

    return smallest, largest

print(min_max([45, 12, 78, 3, 56]))

lowest, highest = min_max([45, 12, 78, 3, 56])
print(lowest, highest)



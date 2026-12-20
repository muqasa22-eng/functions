# B5
def max_of_three(a, b, c):
    largest = a

    if b > largest:
        largest = b

    if c > largest:
        largest = c

    return largest

print(max_of_three(12, 45, 9))
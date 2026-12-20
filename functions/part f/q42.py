#F6
def digit_sum(n):
    n = abs(n)

    if n == 0:
        return 0

    return n % 10 + digit_sum(n // 10)

print(digit_sum(4567))
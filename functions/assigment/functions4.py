def circle(radius):
    area = 3.14 * radius * radius
    circumference = 2 * 3.14 * radius

    return area, circumference

a, c = circle(5)

print("Area:", a)
print("Circumference:", c)
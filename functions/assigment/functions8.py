def student(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

student(name="Ali", age=20, city="Bahawalpur")
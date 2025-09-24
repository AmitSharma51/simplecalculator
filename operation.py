def add(a, b):
    return a + b


def sub(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return ("Error: cannot divide by zero")
    return a/b


# print("Enter a number between 1-4")
# num = int(input(""))
# if num == 1:
#     print(f"the addition is {add(10, 5)}")
# elif num == 2:
#     print(f"the subtraction is {sub(10, 5)}")
# elif num == 3:
#     print(f"the division is {divide(10, 5)}")
# elif num == 4:
#     print(f"the multiplication is {multiply(10, 5)}")

# Write a function that takes any number of numbers and returns their sum.

def add(*args):
    c = 0
    for i in args:
        c += i
    return c


result = add(10, 20, 30, 40)
print(f"The total is {result}")
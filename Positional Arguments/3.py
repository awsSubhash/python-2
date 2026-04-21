# Write a function that calculates the area of a rectangle using positional arguments.

def rectangle (length, width):
    cal = length * width
    print("area of rectangle is ", cal)

a = float(input("what is length"))

b = float(input("what is width"))

rectangle(a, b)
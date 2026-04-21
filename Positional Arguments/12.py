# Multiply all numbers passed into the function.

def mul(*args):
    c = 1
    for i in args:
        c *= i
    return c

#a = list(map(int, input().split()))

a = list(map(int, input("enter any number").split()))


result = mul(*a)

print(f"The total is {result}")


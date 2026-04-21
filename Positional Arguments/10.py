# Find the maximum number from given arguments.

def max(*a):
    c = 0
    for i in a:
        if i > c:
            c = i
            return c
        

result = max(1, 20, 30, 40)

print(f"The maximum number is {result}")




# Count how many arguments were passed.

def count_args(*args):
    c = 0
    for i in args:
     c += 1
    return c

a = input("enter any number").split()


result = count_args(*a)

print(f"The total number of arguments is {result}")



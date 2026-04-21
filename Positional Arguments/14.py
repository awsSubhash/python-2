# Return only even numbers from given arguments.

def even(*args):
    for i in args:
        if i % 2 == 0:
            return i
        

a = list(map(int, input("enter any number").split()))

result = even(*a)

print(f"The total is {result}")


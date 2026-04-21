# Print all arguments in reverse order.

def reve(*args):
    for i in args[::-1]:
        print(i)

a = list(map(int, input("enter any number").split()))

result = reve(*a)

print(f"The total is {result}")

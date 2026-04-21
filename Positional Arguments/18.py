# Build a grading system that accepts multiple marks and returns grade.

def grade(*marks):
    c = 0
    for i in marks:
        c += i
    if c >= 200:
        return "A"
    elif c >= 150:
        return "B"
    elif c >= 100:
        return "C"
    else:
        return "D"

a = list(map(int, input("enter marks").split()))

result = grade(*a)

print(f"The total is,{result}")


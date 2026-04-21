# Build a function calculate_bill(*prices) that returns total bill amount.

def calculate_bill(*prices):
    total = 0
    for i in prices:
        total += i
    return total

a = list(map(int, input("enter order price").split()))

result = calculate_bill(*a)

print(f"The total is {result}")


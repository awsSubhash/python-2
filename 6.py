# Function to calculate interest (default rate = 5%)

def calculate_interest(principal, rate=5):
    print(f"Principal amount RS: = {principal}, rate: = {rate}%")
    interest = (principal * rate) / 100
    return interest

a = float(input("enter the principal amount: "))

print("interest is RS :", calculate_interest(a))


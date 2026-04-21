# Function to calculate salary (default bonus = 1000)


def calculate_slary(salary, bonus=1000):
    print("your bonus is: ", bonus)
    total_salary = salary + bonus
    return total_salary



a = int(input("Enter the salary: " ))

print("Total salary:",     calculate_slary(a))


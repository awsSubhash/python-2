# Define a function that takes three numbers and returns the largest.


def lar(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        print("number 1 is largest", num1)
        return num1
    elif num2 >= num1 and num2 >= num3:
        print("number 2 is largest", num2)
        return num2
    else:
        print("number 3 is largest", num3)
        return num3

    
lar(1, 1, 14545)
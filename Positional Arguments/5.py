# Write a function that multiplies four positional arguments.

def multi_txt(text, num, num1, num2):
    total = text * num * num1 * num2
    print("Total = ", total)

a = int(input("enter any number"))

b = int(input("enter any number"))

c = int(input("enter any number"))

d = int(input("enter any number"))

multi_txt(a, b, c, d )

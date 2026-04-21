# Function to greet user (default = "Guest")

def greet_user(name="guest"):
    print("Hello, " + name + "!")
b = input("enter your name:")

greet_user(b)
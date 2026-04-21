# Function to create username (default domain = "gmail.com")

def create_username(name, domain="gmail.com"):
    full_username = name + "@" + domain
    return full_username


a = input("enter your name:")

print(create_username(a))


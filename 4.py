# Function to print user role (default = "user")

def pirnt_user(name, role="user"):
    print(f" {name} is a {role}")


a = input("enter your name:")


# with default value

print(pirnt_user(name=a))

print(pirnt_user(name=a, role="admin"))
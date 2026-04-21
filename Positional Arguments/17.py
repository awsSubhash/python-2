# Create a function that finds the longest word from inputs.


def long(*word):
    longest = max(word, key=len)
    return longest

a = input("enter any word").split()

find_long = long(*a)

print(f"the long word is {find_long}")
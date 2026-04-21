# Create a shopping cart function that prints all items added.

def shopping_cart(*items):
    print("Items in your shopping cart:")
    for item in items:
        print(f"- {item}")


a = input("enter the items you want to add to your shopping cart (separated by commas): ").split(",")

cart = shopping_cart(*a)

print(f"Your shopping cart contains: {cart}")
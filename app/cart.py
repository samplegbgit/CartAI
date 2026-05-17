cart_items = []

def add_to_cart(item):
    cart_items.append(item)
    print(f"{item} added to cart!")

def view_cart():
    print("\n--- Your Cart ---")
    if not cart_items:
        print("Cart is empty")
    else:
        for item in cart_items:
            print(item)

def checkout(products):
    total = 0

    for item in cart_items:
        for name, price in products:
            if item.lower() == name.lower():
                total += float(price)

    print("\nTotal Amount: ₹", total)
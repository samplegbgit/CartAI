from cart import add_to_cart, view_cart, checkout
from utils.loader import load_products

products = load_products("../data/products.csv")

while True:
    print("\n1. View Products")
    print("2. Add to Cart")
    print("3. View Cart")
    print("4. Checkout")
    print("5. Exit")

    choice = input("Choose: ")

    if choice == "1":
        print("\nAvailable Products:")
        for name, price in products:
            print(f"{name} - ₹{price}")

    elif choice == "2":
        item = input("Enter product name: ")
        add_to_cart(item)

    elif choice == "3":
        view_cart()

    elif choice == "4":
        checkout(products)

    elif choice == "5":
        break
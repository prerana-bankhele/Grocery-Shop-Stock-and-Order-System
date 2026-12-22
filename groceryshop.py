
# Grocery Shop Stock and Order System

# 1. Dictionary (Store Products)
products = {}

# 2. Set (Avoid Duplicate Product Codes)
product_codes = set()

# 3. Queue (Customer Orders)
orders = []

# 4. Stack (Recently Viewed Products)
history = []

# Add Product
def add_product():
    code = input("Enter product code: ")

    if code in product_codes:
        print("Product already exists!")
    else:
        name = input("Enter product name: ")
        quantity = int(input("Enter quantity: "))

        products[code] = {
            "name": name,
            "quantity": quantity
        }

        product_codes.add(code)
        print("Product added successfully!")


# Search Product
def search_product():
    code = input("Enter product code: ")

    if code in products:
        print("Product:", products[code])
        history.append(code)
    else:
        print("Product not found!")


# Add Customer Order
def add_order():
    order = input("Enter customer order: ")
    orders.append(order)
    print("Order added!")


# Process Order (Queue)
def process_order():
    if len(orders) > 0:
        print("Processed Order:", orders.pop(0))
    else:
        print("No orders available!")


# Go Back (Stack)
def go_back():
    if len(history) > 1:
        history.pop()
        print("Previous Product:", products[history[-1]])
    else:
        print("No previous product!")


# Linked List Example
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

first = Node("Rice")
second = Node("Sugar")
third = Node("Wheat")

first.next = second
second.next = third

def show_linked_list():
    temp = first
    while temp:
        print(temp.data)
        temp = temp.next


# Tree Example
category = {
    "Grocery": ["Food", "Drinks"],
    "Food": ["Rice", "Wheat"],
    "Drinks": ["Milk", "Juice"]
}

def show_category():
    for parent, children in category.items():
        print(parent, "->", children)


# Main Menu
while True:
    print("\n===== GROCERY SHOP SYSTEM =====")
    print("1. Add Product")
    print("2. Search Product")
    print("3. Add Order")
    print("4. Process Order")
    print("5. Go Back")
    print("6. Show Linked List")
    print("7. Show Categories")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        search_product()
    elif choice == "3":
        add_order()
    elif choice == "4":
        process_order()
    elif choice == "5":
        go_back()
    elif choice == "6":
        show_linked_list()
    elif choice == "7":
        show_category()
    elif choice == "8":
        print("Thank you for using Grocery Shop System!")
        break
    else:
        print("Invalid choice!")

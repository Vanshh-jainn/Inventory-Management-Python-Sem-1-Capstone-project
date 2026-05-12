# simple login system for my stationery project
def login():
    pwd = "vansh123"
    user_pwd = input("Enter password: ")
    if user_pwd == pwd:
        print("Login successful!\n")
        return True
    else:
        print("Wrong password! Access denied.")
        return False


# inventory data will be stored here
items = {}
cats = set()


def add_item(items):
    item_code = input("Enter item code: ").strip()
    if item_code in items:
        print("Item already exists! try editing it.\n")
        return

    item_name = input("Enter item name: ")
    stock = int(input("How many items in stock: "))
    price = float(input("Enter price: "))
    cat = input("Enter category: ")

    items[item_code] = {
        "name": item_name,
        "stock": stock,
        "price": price,
        "cat": cat,
        "desc": ("no brand", "generic")
    }
    cats.add(cat)
    print("Item added successfully!\n")


def edit_item(items):
    code = input("Enter item code to update: ").strip()
    if code not in items:
        print("Item not found.\n")
        return

    print("Old data:", items[code])
    new_stock = int(input("Enter new stock: "))
    new_price = float(input("Enter new price: "))
    items[code]["stock"] = new_stock
    items[code]["price"] = new_price
    print("Item updated!\n")


def delete_item(items):
    code = input("Enter item code to delete: ").strip()
    if code in items:
        del items[code]
        print("Item deleted.\n")
    else:
        print("No item with that code!\n")


def search_item(items):
    term = input("Enter name or code to search: ").strip().lower()
    found = []
    for code, info in items.items():
        if term in code.lower() or term in info["name"].lower():
            found.append((code, info))
    if found:
        print("\nFound items:")
        for code, info in found:
            print(f"{code}: {info['name']} (stock: {info['stock']}, price: ₹{info['price']})")
    else:
        print("Nothing found.\n")


# reports part
def total_value(items):
    total = sum(info["stock"] * info["price"] for info in items.values())
    print(f"Total stock value: ₹{total:.2f}\n")


def low_stock(items):
    print("Low stock items (less than 5):")
    for code, info in items.items():
        if info["stock"] < 5:
            print(f"{code} -> {info['name']} ({info['stock']})")
    print()


def cat_summary(items):
    data = {}
    for info in items.values():
        c = info["cat"]
        data[c] = data.get(c, 0) + info["stock"]
    print("\nCategory summary:")
    for c, val in data.items():
        print(f"{c}: {val}")
    print()


def reports(items):
    print("\n--- Reports ---")
    print("1. Total Value")
    print("2. Low Stock")
    print("3. Category Summary")
    ch = input("Enter option: ")
    if ch == "1":
        total_value(items)
    elif ch == "2":
        low_stock(items)
    elif ch == "3":
        cat_summary(items)
    else:
        print("Invalid option.\n")


def menu():
    print("\n--- Stationery Inventory ---")
    print("1. Add Item")
    print("2. Edit Item")
    print("3. Delete Item")
    print("4. Search Item")
    print("5. Reports")
    print("6. Exit")
    return input("Enter your choice: ")


def main():
    ok = login()
    if not ok:
        return

    while True:
        c = menu()
        if c == "1":
            add_item(items)
        elif c == "2":
            edit_item(items)
        elif c == "3":
            delete_item(items)
        elif c == "4":
            search_item(items)
        elif c == "5":
            reports(items)
        elif c == "6":
            print("Exiting... thanks!")
            break
        else:
            print("Invalid choice, try again.\n")


if __name__ == "__main__":
    main()

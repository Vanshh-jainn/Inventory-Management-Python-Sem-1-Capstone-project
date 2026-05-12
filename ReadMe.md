# 🗂️ Stationery Inventory Management System

A simple command-line based inventory management system built in Python, designed for managing stationery shop stock efficiently.

---

## 📋 Features

- 🔐 **Password-protected login** — restricts unauthorized access
- ➕ **Add items** — register new stationery items with code, name, stock, price, and category
- ✏️ **Edit items** — update stock quantity and price of existing items
- 🗑️ **Delete items** — remove items from inventory by item code
- 🔍 **Search items** — find items by name or item code
- 📊 **Reports** — generate useful inventory reports:
  - Total stock value (in ₹)
  - Low stock alerts (items with less than 5 units)
  - Category-wise stock summary

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x installed on your system
- No external libraries required — uses only built-in Python

### Running the Project

```bash
python inventory.py
```

On launch, you'll be prompted to enter a password. After successful login, the main menu appears.

### Default Password

```
vansh123
```

> ⚠️ **Note:** The password is currently hardcoded in the script. For production use, consider storing it securely (e.g., hashed in a config file or database).

---

## 🖥️ Usage

```
--- Stationery Inventory ---
1. Add Item
2. Edit Item
3. Delete Item
4. Search Item
5. Reports
6. Exit
```

### Adding an Item
Enter a unique item code, item name, stock quantity, price, and category when prompted.

### Editing an Item
Provide the item code — you can update its stock and price.

### Deleting an Item
Enter the item code to permanently remove it from inventory.

### Searching
Type any part of the item name or code to find matching results.

### Reports
Choose from:
1. **Total Value** — calculates total worth of all inventory
2. **Low Stock** — lists items with fewer than 5 units
3. **Category Summary** — shows total stock grouped by category

---

## 📁 Project Structure

```
stationery-inventory/
│
└── inventory.py       # Main Python script (all logic included)
```

---

## ⚠️ Known Limitations

- Inventory data is stored **in memory only** — all data is lost when the program exits (no file/database persistence yet)
- Password is hardcoded in plain text
- Item description is currently fixed as `("no brand", "generic")` for all items

---

## 🔮 Possible Improvements

- [ ] Save and load inventory from a CSV or JSON file
- [ ] Hash the password or support multiple users
- [ ] Allow editing item name and category
- [ ] Add a bill/invoice generator
- [ ] Build a GUI using Tkinter

---

## 👨‍💻 Author

**Vansh**
A beginner Python project for learning inventory management concepts.

---

## 📄 License

This project is open source and free to use for personal or educational purposes.
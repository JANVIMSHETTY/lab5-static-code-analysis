"""Inventory Management System Module."""

import json


def add_item(item_name, quantity=0, stock_data=None):
    """Add a new item with the given quantity to the inventory."""
    stock_data[item_name] = stock_data.get(item_name, 0) + quantity


def remove_item(item_name, stock_data):
    """Remove an item from the inventory."""
    try:
        del stock_data[item_name]
    except KeyError:
        print(f"Item '{item_name}' not found in inventory.")


def get_quantity(item_name, stock_data):
    """Get the quantity available for a given item."""
    return stock_data.get(item_name, 0)


def load_data(filename="inventory.json"):
    """Load inventory data from a JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("No existing inventory data found, starting fresh.")
        return {}


def save_data(stock_data, filename="inventory.json"):
    """Save the current inventory data to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(stock_data, file, indent=4)


def print_data(stock_data):
    """Print all inventory items and their quantities."""
    if not stock_data:
        print("Inventory is empty.")
    else:
        for item, qty in stock_data.items():
            print(f"{item}: {qty}")


def check_low_items(stock_data, threshold=5):
    """Display items whose quantities are below a specified threshold."""
    low_items = [item for item, qty in stock_data.items() if qty < threshold]
    if low_items:
        print("Low stock items:")
        for item in low_items:
            print(f"  - {item}")
    else:
        print("All items have sufficient stock.")


def main():
    """Main function to run the inventory system."""
    stock_data = load_data()
    add_item("Apples", 10, stock_data)
    add_item("Bananas", 3, stock_data)
    print_data(stock_data)
    check_low_items(stock_data)
    save_data(stock_data)


if __name__ == "__main__":
    main()

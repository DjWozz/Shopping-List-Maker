"""This is a command-line app for managing a shopping list.

Items and amounts are stored in a dictionary and saved to a JSON file
after every change, so the list persists between runs.
"""


import json

SHOPPING_LIST_FILE = "list.json"

def normalize(item):
    """Return an item name stripped of whitespace and lowercased."""
    return item.strip().lower()

class Cart:
    """A shopping list that maps item names to amounts.

    Item names are normalized on every call, so "  Banana " and "banana"
    refer to the same item.

    Attributes:
        items (dict): Maps normalized item names to integer amounts.
    """
    def __init__(self):
        self.items = {}
        
    def get(self, item):
        """Return the amount for an item, or None if it is not in the cart."""
        return self.items.get(normalize(item))
        
    def add(self, item, amount):
        """Add an item with an amount.

        Overwrites the amount if the item already exists, so callers
        should check `item in cart` first.
        """
        self.items[normalize(item)] = amount
        
    def remove(self, item):
        """Remove an item from the cart.

        Raises:
            KeyError: If the item is not in the cart.
        """
        self.items.pop(normalize(item))
            
    def clear(self):
        """Remove every item from the cart."""
        self.items.clear()
            
    def get_items(self):
        """Return a view of all (item, amount) pairs."""
        return self.items.items()
        
    def update(self, item, amount):
        """Set a new amount for an item."""
        self.items[normalize(item)] = amount
        
    def save(self):
        """Write the cart to SHOPPING_LIST_FILE as JSON."""
        with open(SHOPPING_LIST_FILE, "w", encoding="utf-8") as file:
            json.dump(self.items, file, indent=4)
            
    def load(self):
        """Read the saved cart from SHOPPING_LIST_FILE.

        Returns:
            dict: The saved items, or the current items if the file is
            missing or contains invalid JSON. Note that this returns the
            data without assigning it to self.items.
        """
        try:
            with open(SHOPPING_LIST_FILE, "r", encoding="utf-8") as file:
                return json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            return self.items
        
    def __len__(self):
        """Return the number of distinct items in the cart."""
        return len(self.items)
        
    def __contains__(self, item):
        """Return True if the (normalized) item is in the cart."""
        return normalize(item) in self.items
        
# ------------------------------------------
        
def ask_amount():
    """Prompt for an amount and validate it.

    Returns:
        int | None: A positive whole number, or None if the input was
        not a number or was zero or negative.
    """
    try:
        amount = int(input("Pick an amount: "))
    except ValueError:
        return None
    return amount if amount > 0 else None
    
# ------------------------------------------
               
cart = Cart()

def main():
    """Run the interactive menu; changes are saved as soon as they are made."""
    
    cart.items = cart.load()
    while True:
        print("--Shopping List Maker--")
        print("1 - Add an item")
        print("2 - Remove an item")
        print("3 - View an item")
        print("4 - Update an item")
        print("5 - View your list")
        print("6 - Clear your list")
        print("7 - Exit")
        
        option = input("Pick an option: ")
        
        if option == "1":
            item = normalize(input("Enter an item to add: "))
            if item in cart:
                print(f"{item} is already in the cart.")
            elif item == "":
                print("Item cannot be blank.")
            else:
                amount = ask_amount()
                if amount is None:
                    print("Invalid amount.")
                else:
                    cart.add(item, amount)
                    cart.save()
                    print(f"{item} added successfully at the amount of {amount}.")
                
        elif option == "2":
            item = normalize(input("Enter an item to remove: "))
            if item not in cart:
                print("Invalid item.")
            else:
                cart.remove(item)
                cart.save()
                print(f"{item} removed successfully.")
                
        elif option == "3":
            item = normalize(input("Enter an item: "))
            amount = cart.get(item)
            if item in cart:
                print(f"{item.capitalize()}: {amount}")
            else:
                print(f"{item} is not in the cart.")
            
        elif option == "4":
            item = normalize(input("Enter an item to update: "))
            if item not in cart:
                print(f"{item} is not in the cart.")
            else:
                amount = ask_amount()
                if amount is None:
                    print("Invalid amount.")
                else:
                    cart.update(item, amount)
                    cart.save()
                    print(f"{item} updated to '{amount}' successfully.")
                
        elif option == "5":
            if not cart:
                print("Your list is empty.")
            else:
                for index, (item, amount) in enumerate(cart.get_items(), start=1):
                    print(f"{index} - {item.capitalize()}: {amount}")
                
        elif option == "6":
                if not cart:
                    print("Your list is empty.")
                else:
                    ensure = input("Are you sure? [Y/N]: ").strip().lower()
                    if ensure == "y":
                        print("List cleared successfully.")
                        cart.clear()
                        cart.save()
                    elif ensure == "n":
                        print("Canceled.")
                    else:
                        print("Invalid option.")
                        
        elif option == "7":
            print("Exiting Program...")
            break
        else:
                print("Invalid option.")
                
if __name__ == "__main__":
    main()

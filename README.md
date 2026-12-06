# Shopping-List-Manager
A command-line application for creating and modifying a shopping list. It uses a `Cart` class to keep the data and logic running together, and saves every change into a JSON file.

This is the second project in a pair. I first built [User Configuration Manager](https://github.com/DjWozz/User-Configuration-Manager) with plain functions, then rebuilt the same load/edit/save idea around a class.

## Features

- Add, update, remove and clear items from a single menu
- View the whole list or a single item
- Saves automatically after every change
- Item names are cleaned up (whitespace trimmed, case-insensitive), so `"  Apple "` and `"apple"` are the same item
- Rejects blank item names and amounts that are not positive whole numbers
- Starts with an empty list if the save file is missing or corrupted

## Requirements:

- Python 3.8 or newer

It doesn't require any external package (pytest is only needed for the tests)

## How to run

```bash
python shopping_list.py
```

The first save creates `list.json` in the same folder, starting with an empty list (dictionary)

## Example session

```text
--Shopping List Maker--
1 - Add an item
2 - Remove an item
3 - View an item
4 - Update an item
5 - View your list
6 - Clear your list
7 - Exit
Pick an option: 1
Enter an item to add: Apple
Pick an amount: 5
apple added successfully at the amount of 5.
(menu repeats)
1 - Add an item
2 - Remove an item
3 - View an item
4 - Update an item
5 - View your list
6 - Clear your list
7 - Exit
Pick an option: 2
Enter an item to remove: APPLE
apple removed successfully.
```

## How it works

- The list is stored by (item, amount) as key-value pairs inside a dictionary in the `Cart` class.
- Every `Cart` method that takes an item name passes it through `normalize()`, so the cleanup can't be forgotten.
- `Cart.load()` reads `list.json` at start, `Cart.save()` saves the list and is called at every change.
- `main()` only handles input and output. The list logic lives in the class, which keeps it easy to test.

## Running the tests

```bash
pip install pytest
python -m pytest
```

Run the commands from the project folder. The tests use a temporary file, so they never touch your real `list.json`.

## Credits

The test suite was written with AI assistance (Claude) and reviewed and extended by me.

## Possible improvements:
- Make the `Cart` methods safe on their own: `remove()` currently raises a `KeyError` for a missing item and `add()` silently overwrites, because `main()` does the checking.
- Check that the loaded JSON is a dictionary before using it.
- Add tests for the menu in `main()`.
- A more polished menu (for example with the `rich` library).

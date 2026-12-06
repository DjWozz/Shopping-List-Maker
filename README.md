# Shopping-List-Manager
A command-line application for creating and modifying a shopping list. It uses a `shopping list` class to keep the data and logic running together, and saves every change into a JSON file.

After building a function-based project, I rebuilt the same JSON-CRUD idea around a class.

## Features

- Add, update, delete, view(the full list or a single item) and clear a list from a single menu.
- Saves changes as soon as they are made.
- Input is cleaned up (whitespace trimmed and case-insensitive keys)
- Uses an empty list if the file is missing or corrupted
- Blank or negative values are not accepted.

## Requirements:

- Python 3.8 or newer (doesn't require any external package)

## How to run

```bash
python shopping_list.py
```

The first run creates `shopping_list.json` in the same folder, starting with an empty list (dictionary)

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
```
```text
--Shopping List Maker--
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
- Load_list() reads `shopping_list.json` at start, save_list() saves the list and is called at every option.

## Running the tests

```bash
pip install pytest
python -m pytest
```

- Test suite written with AI assistance (Claude) and reviewed and extended by me.


## Possible improvements:
- A more interactive and visual menu.
- Better error handling in the methods `Cart` class methods.

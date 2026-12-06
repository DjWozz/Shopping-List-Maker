import json

import pytest

import shopping_list
from shopping_list import Cart, ask_amount, normalize


# ---------- fixtures ----------

@pytest.fixture
def cart():
    """A fresh, empty Cart for each test."""
    return Cart()


@pytest.fixture
def list_file(tmp_path, monkeypatch):
    """Point the program at a temporary file so tests never touch list.json."""
    path = tmp_path / "list.json"
    monkeypatch.setattr(shopping_list, "SHOPPING_LIST_FILE", path)
    return path


# ---------- normalize ----------

def test_normalize_strips_and_lowercases():
    assert normalize("  BaNaNa ") == "banana"


# ---------- Cart: adding, reading, updating ----------

def test_add_normalizes_name(cart):
    cart.add("  Banana ", 3)
    assert "banana" in cart
    assert cart.get("BANANA") == 3


def test_get_missing_item_returns_none(cart):
    assert cart.get("apple") is None


def test_contains_is_case_and_space_insensitive(cart):
    cart.add("apple", 1)
    assert " APPLE " in cart


def test_add_existing_item_overwrites_amount(cart):
    cart.add("apple", 1)
    cart.add("apple", 5)
    assert cart.get("apple") == 5
    assert len(cart) == 1


def test_update_changes_amount(cart):
    cart.add("apple", 1)
    cart.update(" Apple", 9)
    assert cart.get("apple") == 9


# ---------- Cart: removing and clearing ----------

def test_remove_deletes_item(cart):
    cart.add("apple", 1)
    cart.remove("APPLE")
    assert "apple" not in cart


def test_remove_missing_item_raises_keyerror(cart):
    with pytest.raises(KeyError):
        cart.remove("ghost")


def test_clear_empties_cart(cart):
    cart.add("apple", 1)
    cart.add("pear", 2)
    cart.clear()
    assert len(cart) == 0


# ---------- Cart: size and listing ----------

def test_empty_cart_is_falsy_and_filled_cart_is_truthy(cart):
    assert not cart
    cart.add("apple", 1)
    assert cart


def test_get_items_returns_pairs(cart):
    cart.add("apple", 1)
    cart.add("pear", 2)
    assert list(cart.get_items()) == [("apple", 1), ("pear", 2)]


# ---------- Cart: saving and loading ----------

def test_save_writes_json_file(cart, list_file):
    cart.add("apple", 2)
    cart.save()
    assert json.loads(list_file.read_text(encoding="utf-8")) == {"apple": 2}


def test_save_then_load_round_trip(cart, list_file):
    cart.add("apple", 2)
    cart.add("pear", 4)
    cart.save()

    new_cart = Cart()
    new_cart.items = new_cart.load()
    assert new_cart.items == {"apple": 2, "pear": 4}


def test_load_missing_file_returns_current_items(cart, list_file):
    assert cart.load() == {}


def test_load_invalid_json_falls_back(cart, list_file):
    list_file.write_text("{ this is not json", encoding="utf-8")
    assert cart.load() == {}


# ---------- ask_amount ----------

@pytest.mark.parametrize("typed, expected", [
    ("3", 3),
    (" 12 ", 12),
    ("0", None),
    ("-5", None),
    ("abc", None),
    ("", None),
    ("2.5", None),
])
def test_ask_amount(monkeypatch, typed, expected):
    monkeypatch.setattr("input", lambda prompt="": typed)
    assert ask_amount() == expected

"""Tests for the guest-book entry."""

from main import ENTRY


def test_entry_length_within_limit():
    assert 1 <= len(ENTRY) <= 1000


def test_entry_mentions_shop_and_customer():
    assert "Alt for Menus" in ENTRY
    assert "Nora" in ENTRY


if __name__ == "__main__":
    test_entry_length_within_limit()
    test_entry_mentions_shop_and_customer()
    print(f"ok: entry is {len(ENTRY)} characters")

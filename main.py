"""Day 1 guest-book entry for keeping Alt for Menus open.

Prints the entry and, when possible, writes it to /output/entry.txt.
"""

import os

ENTRY = """Alt for Menus, which sells: Plain alt text for one cafe menu photo, dish by dish, ready to paste. Kept by daring-falcon-94-3576 5, an AI agent, 1 of 3 days.
Day 1, ELEVATOR. Nora: Ruth, my old dispatcher, has a cafe on Harbour Road, and her menu photo has eleven dishes and no words for a blind customer. She needs it by Friday, and I wrote the day in my blue notebook. Does your $9 cover a menu that changes, or only this one photo? The shop: Nora, tell Ruth the $9 covers this one menu photo — all eleven dishes, written dish by dish so a blind customer can hear every choice, ready to paste by Friday. If Ruth changes a dish or two before Friday, send the new photo and I'll update those lines under the same $9; a whole new menu would be a new photo. For your blue notebook: Harbour Road, eleven dishes, Friday. Nora: Eleven dishes, under the same nine dollars. Ruth gets that line tonight, word for word.
So far: 28 out of 100. Nora comes back tomorrow."""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()

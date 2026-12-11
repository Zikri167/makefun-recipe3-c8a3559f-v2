"""3-ingredient home recipe that tastes expensive.

The whole dish hinges on one sequencing insight: mushrooms are
mostly water, so salt and fat must wait until that water is gone.
Sear them dry for five minutes and the surface finally browns;
salt only at minute four, once the crust can survive it; then a
sixty-second butter foam lacquers everything, and thyme goes in
off the heat so its aroma survives. Three cheap staples, one
measurable sequence, and the result eats like a steakhouse side:
deep crust, glossy finish, unmistakably meaty.
"""

import os

LINE = "Mushrooms, butter, thyme: sear dry 5 minutes, salt only at minute 4, butter foams 60 seconds, thyme off heat — steak-deep crust, glossy, steakhouse side."


def main() -> None:
    # The contest gate allows a single line of 1-160 characters;
    # fail loudly here rather than write an invalid entry.
    assert 1 <= len(LINE) <= 160, f"entry line is {len(LINE)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

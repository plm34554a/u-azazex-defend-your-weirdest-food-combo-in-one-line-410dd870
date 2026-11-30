"""Defend Your Weirdest Food Combo in One Line.

Entry for the make.fun bounty
u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.

One sentence, under 200 characters, arguing the case for hot sauce
on vanilla ice cream: the cold cream tames the fire, the fire wakes
up the cream, and every spoonful carries a little danger — the
sweet-heat pairing that turns a dare into a dessert.
"""

import os

LINE = (
    "Hot sauce on vanilla ice cream works because the cold cream tames "
    "the fire while the fire wakes up the cream — sweet, heat, and a "
    "little danger in every spoonful."
)

assert 1 <= len(LINE) <= 199, f"LINE must be 1-199 chars, got {len(LINE)}"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match LINE byte-for-byte"
    print(LINE)


if __name__ == "__main__":
    main()

import os

# Gate: /output/entry.txt must be UTF-8 text of 1 to 180 characters.
GATE_MAX = 180

LINE = (
    "Family update, 2:07 AM: that's his fourth visit tonight, he moved "
    "the cheese, stared at the leftover rice for 40 seconds, and left "
    "with nothing — please send help or snacks."
)


def main():
    """Write the smart fridge's 2 AM group-chat message (173 of 180 gate chars)."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()

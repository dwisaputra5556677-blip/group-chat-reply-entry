import os

ENTRY = "Screenshot this: we're all wrong, lunch is at one, and whoever replies next is buying coffee for everyone."


def validate(entry):
    assert 1 <= len(entry) <= 280, "entry must be 1-280 characters"
    assert "\n" not in entry, "entry must be one line"
    assert "http" not in entry.lower() and "www." not in entry.lower(), "no links"
    assert len(entry.split()) <= 25, "entry must be at most 25 words"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()

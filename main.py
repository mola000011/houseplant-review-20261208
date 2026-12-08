import os

ENTRY = "From your windowsill I have seen you at 3 a.m. — you only water me when you are sad, so this drought means you are doing great."


def main():
    assert 1 <= len(ENTRY) <= 199 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == ENTRY


if __name__ == "__main__":
    main()

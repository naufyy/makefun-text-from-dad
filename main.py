import os

TEXT = (
    "Don't tell Mom, but I ate the last slice of pie and blamed the dog. "
    "He took the fall like a pro. He gets bacon Sunday at 7."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()

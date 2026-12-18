import os

LINE = (
    "At midnight I opened the fridge for water and the leftovers "
    "were holding an emergency meeting about me, so I closed the "
    "door before they could vote."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

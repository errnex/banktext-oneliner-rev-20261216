import os

LINE = "It's me, your $9.17: after the $204 espresso machine at 2:07 a.m., I can cover exactly one oat latte and a life lesson."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

"""Robots Moved In: my fridge reorders, judges, and enforces bedtime snacks."""

import os

LINE = "Our smart fridge reordered oat milk, judged the leftover pizza, and now locks at 11 p.m. 'for your own good' — I live with a tiny landlord."


def emit(line):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)


def main():
    emit(LINE)


if __name__ == "__main__":
    main()

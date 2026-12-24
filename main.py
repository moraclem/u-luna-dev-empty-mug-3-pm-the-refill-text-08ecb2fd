import os

LINE = "It's Brenda. Your mug. Dry since 12:03. Refill me by 3:15 or Brenda walks."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

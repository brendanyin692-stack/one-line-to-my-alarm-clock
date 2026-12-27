import os

LINE = "Just five more minutes and I swear I'll sprint to the shower, skip coffee, and never again trust the optimist who set you at midnight."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

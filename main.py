import os

LINE = "Auntie's fried rice: use yesterday's cold rice, toast shrimp paste in hot oil until the neighbors get hungry, then fold in egg ribbons and kecap manis until the grains caramelize at the edges."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

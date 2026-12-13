import os

LINE = "Auntie's nasi goreng: sizzle shrimp paste till the street gets hungry, toss in cold rice and kecap manis, don't stir for 30 seconds, fold in silky egg ribbons—the crispy bits are the inheritance."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

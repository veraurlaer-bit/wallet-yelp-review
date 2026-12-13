import os

LINE = "★☆☆☆☆ Would not be emptied here again: charged $47 at 2 a.m. for a 'life-changing' gadget, still paying for a meditation app untouched since March, then got sat on all day. Nice leather though."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()

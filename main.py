import os

JOKE = "Beginner status: my jokes are like my first code - they work, nobody knows why, and please do not touch the middle part."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()

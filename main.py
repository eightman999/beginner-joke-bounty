import os

JOKE = "I told my computer I needed a break, and now it keeps showing me Kit Kat ads."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w") as f:
        f.write(JOKE + "\n")


if __name__ == "__main__":
    main()

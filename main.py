import os

LINE = "I did not drop. I hid. Your neighbor's router offered a better upload speed and honestly, after three years of your 47 devices, I needed a weekend."


def main():
    text = LINE.strip()
    if len(text) == 0 or len(text) > 200:
        raise ValueError("wi-fi line length is out of range")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

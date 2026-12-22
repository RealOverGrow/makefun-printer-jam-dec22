import os

# Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters, not only white space.
LINE = (
    "In my defence, I printed 31,407 pages in six years without a murmur, "
    "then chose your resignation, ate 'effective immediately,' and kept you employed."
)


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip()
    assert LINE.isascii()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

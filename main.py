import os

ENTRY = (
    "Sorry I'm late: my cat is asleep on both shoes, warming them like "
    "tiny ovens, and every time I reach down she opens one eye like a "
    "bouncer checking ID."
)
LIMIT = 159


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars (limit {LIMIT})")


if __name__ == "__main__":
    main()

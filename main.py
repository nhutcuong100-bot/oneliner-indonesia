import os

ENTRY = "Stand barefoot on black sand at dawn while fishermen haul in their nets and grilled fish smoke drifts from a warung \u2014 that's a Tuesday in Indonesia. Come see what Wednesday tastes like."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry must be 1-280 characters, got {len(ENTRY)}")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

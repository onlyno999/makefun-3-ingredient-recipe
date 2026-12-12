"""Three-ingredient recipe that tastes expensive (make.fun bounty)."""
import os

ENTRY = "Brown butter, miso and hot honey whisked into a glossy sauce for anything roasted: three ingredients, tastes like a tasting menu."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()

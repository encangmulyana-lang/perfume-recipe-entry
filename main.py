import os

ENTRY = """Citrus Veil — Coco Mademoiselle-inspired perfume (10 ml)

Need: 10 ml spray bottle, perfumer's alcohol (or plain high-proof vodka), dropper essential/fragrance oils.

1. Base in bottle: 2 drops patchouli, 1 vetiver, 3 vanilla, 3 white musk. Swirl.
2. Heart: 4 rose (May rose if possible), 3 jasmine, 2 lychee. Swirl.
3. Top: 3 sweet/Sicilian orange, 2 bergamot; keep 2 drops of each aside.
4. Fill to neck with alcohol, cap, shake 30 seconds. Rest 2 hours cool and dark, shake, add reserved citrus — this late 'veil' keeps the opening sparkling instead of sinking into the base.
5. Rest overnight, shake, patch-test, one spray per wrist. Keep off broken skin, away from flame.

Bright orange-bergamot, rose-jasmine with juicy lychee, then patchouli, vetiver, vanilla and clean white musk."""

def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

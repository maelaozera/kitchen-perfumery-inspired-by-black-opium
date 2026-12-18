"""Write a beginner perfume recipe inspired by Black Opium notes."""

import os

ENTRY = """Inspired-By Black Opium: Beginner Kitchen Perfume
Makes 50.0 g perfume (20% fragrance). Weigh on a 0.1 g kitchen scale.
Fragrance (10.0 g total): vanilla absolute 3.0 g; black coffee CO2 extract 2.0 g; jasmine absolute 1.5 g; orange blossom absolute 1.2 g; pear accord 0.8 g; cedarwood essential oil 0.7 g; patchouli essential oil 0.5 g; pink pepper essential oil 0.3 g.
Plus perfumer's alcohol (ethanol) 40.0 g.
Method: In a clean dark glass bottle, add vanilla, coffee, cedar and patchouli; swirl. Add jasmine, orange blossom and pear; swirl. Add pink pepper last. Pour in alcohol, cap, shake gently 1 minute.
Macerate 2-4 weeks in a cool dark place, shaking gently every few days. Rest (cure) 1 more week. If cloudy, filter through a coffee filter into a spray bottle.
Safety: Patch-test inside the elbow; wait 24-48 hours and stop if irritated. Keep away from flames; avoid eyes and broken skin; spray sparingly.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

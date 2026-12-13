"""Write a short original inspired-by home recipe to /output/entry.txt."""

import os

ENTRY = (
    "Rouge Trial 10ml (inspired-by, not the commercial formula)\n"
    "Perfumery supplier: pre-diluted stocks, vial, pipettes; pharmacy: "
    "96% perfumer's alcohol. Spine: saffron over amberwood/ambroxan, fir drying sweetness.\n"
    "Same pipette, about 20 drops/ml. Concentrate, 30 drops = 1.5ml: "
    "ambroxan 10% (ambergris) 8, amberwood accord 7, ethyl maltol 10% (sugar-cane caramel) 4, "
    "safranal 1% (saffron) 3, jasmine sambac absolute 10% 3, "
    "fir balsam absolute 10% 2, Atlas cedarwood 2, low-atranol oakmoss 1% 1.\n"
)

ENTRY += (
    "Diary: Day 0 add ambroxan, amberwood, maltol, fir, cedar, oakmoss; swirl, "
    "cap in the dark. Day 2 add safranal/jasmine last, keeping top bright. "
    "Day 7 add 8.5ml alcohol: 10ml at 15%. Shake gently. "
    "Days 7-21 macerate cool/dark, shaking every 2-3 days; ready when alcohol "
    "bite fades, saffron warm not medicinal.\n"
    "Wear 2 sprays, neck/wrists, do not rub. Patch-test first; stop if irritated, "
    "keep from eyes/flame, obey supplier IFRA limits, oakmoss especially. "
    "Store upright, dark, away from heat."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

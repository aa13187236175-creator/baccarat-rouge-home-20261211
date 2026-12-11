#!/usr/bin/env python3
"""Entry program: writes its text to /output/entry.txt and prints it."""

import os

TEXT = "Baccarat Rouge 540 at Home (original inspired-by blend, 30 ml)\nMaterials (perfumer's alcohol 96%, amber bottle, droppers; oils from a perfumery supplier): saffron absolute (10%), jasmine absolute (10%), amberwood accord, ambergris accord (10% in DPG), fir balsam, cedarwood oil, sugar-cane accord, ambroxan (10% in DPG), oakmoss absolute (10%).\nConcentrate, by drops: saffron 25, jasmine 35, amberwood 55, ambergris 40, ambroxan 45, fir balsam 12, cedar 18, sugar cane 20, oakmoss 6. Add top, then heart, then base, swirling between stages.\nDilution: top up with alcohol to 30 ml (about 18% concentrate).\nMaceration: seal dark and cool 21 days, shake gently every other day; rest 48 hours before wearing.\nUse and storage: patch-test first, 1-2 sprays on pulse points, never on broken skin; keep away from flame and heat, upright in a cool dark place."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()

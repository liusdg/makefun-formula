#!/usr/bin/env python3
"""Entry for make.fun bounty."""
import os

LINE = 'FACE (lock verbatim every time): Mira, 34, botanist; oval face, auburn bob to the jaw, green eyes, 2cm scar above the LEFT brow. STYLE: editorial gouache, sage/cream/ochre, fine grain. LIGHT: soft overcast window from camera-left, gentle falloff. TEMPLATE: [FACE] + [STYLE] + [LIGHT] + [SCENE], 85mm f/2, candid. THREE SCENES: (1) repotting a fern in a bright kitchen; (2) inspecting moss under a rainy bridge; (3) smiling at a flower stall at blue hour. QUALITY CHECKLIST: scar above left brow in all three, eyes identical green, bob same length, palette unchanged, light always from the left — no face drift.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()

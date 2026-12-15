"""Write one short DIY perfume recipe inspired by La Vie Est Belle.

The recipe is built only from that perfume's public notes; it is not
the proprietary formula. Amounts make a 30.0g batch at about 17%
fragrance strength, in 0.1g steps a kitchen scale can weigh.
"""

import os

ENTRY = """Sweet Iris Hour, inspired by La Vie Est Belle (not its formula)
Makes a jammy, cosy 30.0g batch, about 17% strength. Fragrance oils:
Top: blackcurrant 0.3g, pear 0.5g.
Heart: iris 0.6g, jasmine 0.7g, orange blossom 0.4g.
Base: praline 1.0g, vanilla 0.8g, patchouli 0.4g, tonka bean 0.3g.
Perfumer's alcohol 25.0g.
1. Weigh base oils into a clean glass bottle on a kitchen scale.
2. Add heart oils, then top oils, swirling gently after each group.
3. Pour in the alcohol, cap tightly, and roll the bottle to mix.
4. Rest in a dark cupboard 2 weeks, shaking gently daily the first week.
5. Leave still one more day, then decant into a spray bottle.
Patch test first: dab a drop on your inner wrist, wait 24 hours, and stop using it if itching or redness appears.
"""


def main():
    assert 1 <= len(ENTRY) <= 800, "entry must be 1..800 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()

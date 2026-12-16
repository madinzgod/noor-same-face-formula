"""One formula, same face, iteration 5, finisher revision.

Staged v5 again dropped the three scenes and slot defaults;
restoring them on top of v5's one-variable RETRY rule and 4:5
crop lock makes this strictly stronger than the submitted v4:
identity is locked in text, settings, crop and retry method.
"""

import os

# 4:5 aspect locked in the style block -- a changing crop is a
# silent identity variable, so it belongs with seed/reference.
ENTRY = (
    "PASTE verbatim; edit [slots] only: [SCENE=rainy bookshop], "
    "Noor Haddad, 34, heart face, wide-set almond dark-brown "
    "eyes one eye-width apart, straight brows, scar right brow "
    "tail, narrow upturned nose, full lower lip, mole left "
    "cheek, widow's peak, black centre-part to shoulders, "
    "olive skin, pores; matte dry-brush gouache, palette "
    "ultramarine/ochre/terracotta/cream only, 3200K key "
    "camera-left 45°, faint teal rim, low contrast, 4:5, "
    "[POSE=3/4, eyes to viewer], [WARDROBE=ochre coat], "
    "[CAMERA=50mm waist-up]. SCENES: 1 bookshop umbrella; 2 "
    "night train, chin on hand; 3 rooftop dawn laughing -- "
    "mole L, scar R, key L. NEVER: new face, filter, "
    "gloss, extra people, text, bad hands. SWAP Noor = new "
    "character, same series. LOCK seed + reference (identity "
    "high); vary seed only with scene. CHECK mole L + scar R, "
    "eyes, hairline, palette/key/rim, 5 fingers; any no = "
    "reject, then RETRY one variable only, anchors fixed. "
    "FIX drift -> mole+scar first; palette -> 4 colours; "
    "gloss -> 'matte, no shine'."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert "\n" not in ENTRY and ENTRY.strip()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()

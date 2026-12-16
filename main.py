"""One formula, same face, iteration 9.

v8's MASTER step solved the cold start but FIX and the
expression invariant were trimmed to fit. v9 restores both by
compressing NEVER and CHECK, so the entry ends with a repair
for each failure instead of only a rejection.
"""

import os

# FIX returns at the end, where a user with a failed render
# actually looks. Revision completes FIX with the hands repair
# (waist-up crop) so every CHECK item has a matching fix.
ENTRY = (
    "PASTE verbatim, edit [slots]: [SCENE=bookshop] Noor "
    "Haddad, 34, heart face, soft-square jaw, short chin, "
    "wide-set almond dark-brown eyes one eye-width apart, "
    "straight brows, scar right brow tail, narrow upturned "
    "nose one eye wide, full lower lip, mouth 1.5 eyes wide, "
    "mole left cheek, widow's peak, black centre-part, olive "
    "skin, pores; matte gouache, fine grain, no "
    "outline, palette ultramarine/ochre/terracotta/cream only, "
    "3200K key camera-left 45°, shadow right "
    "cheek, faint teal rim, low contrast, 4:5, head 1/3 frame, "
    "[POSE=3/4 to viewer], [WARDROBE=ochre coat], [CAMERA=50mm "
    "waist-up], anchors any expression. MASTER scene 1, "
    "freeze as reference. SCENES 1 bookshop, 2 train, 3 "
    "rooftop laughing -- mole L, scar R, key L. NEVER new "
    "face/filter/gloss/people/text/bad hands. SWAP Noor = new "
    "character. LOCK seed+reference (identity high). CHECK "
    "mole L + scar R, ratios, "
    "palette/key/rim, 5 fingers; any no = reject, "
    "RETRY one variable. FIX drift -> mole+scar first; "
    "palette -> 4; hands -> waist-up."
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

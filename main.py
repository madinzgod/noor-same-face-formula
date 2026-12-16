"""One formula, same face, iteration 6.

v5 locked identity in words, settings, crop and retry method,
but its face was a feature list, not proportions, and its light
had direction without shadow geometry. v6 adds measurable
ratios (nose and mouth in eye-widths) and where the shadow
must fall, so drift becomes checkable, not a matter of taste.
"""

import os

# Ratios sit inside the face block, shadow geometry inside the
# light block. Revision: expression and wardrobe are the two
# slots users abuse, so both get an invariant -- age/anchors
# hold under any expression, wardrobe colours come from the
# locked palette only.
ENTRY = (
    "PASTE verbatim, edit [slots]: [SCENE=rainy bookshop], "
    "Noor Haddad, 34, heart face, wide-set almond dark-brown "
    "eyes one eye-width apart, straight brows, scar right brow "
    "tail, narrow upturned nose one eye wide, full lower lip, "
    "mouth 1.5 eyes wide, mole left cheek, widow's peak, "
    "black centre-part, olive skin, pores; matte "
    "dry-brush gouache, fine grain, soft edges, no outline, "
    "palette ultramarine/ochre/terracotta/cream only, 3200K "
    "key camera-left 45°, shadow right cheek, faint teal rim, "
    "low contrast, 4:5, [POSE=3/4 to viewer], "
    "[WARDROBE=ochre coat, palette only], [CAMERA=50mm "
    "waist-up], age/anchors hold any expression. "
    "SCENES 1 bookshop umbrella; 2 night train; 3 rooftop "
    "dawn laughing -- mole L, scar R, key L. NEVER "
    "new face/filter/gloss/people/text/bad hands. SWAP Noor = "
    "new character, same series. LOCK seed + reference "
    "(identity high). CHECK mole L + scar R, ratios, hairline, "
    "palette/key/rim, 5 fingers; any no = reject, RETRY one "
    "variable only. FIX drift -> mole+scar first; palette -> 4."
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

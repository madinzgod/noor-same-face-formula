"""One formula, same face, iteration 4, finisher revision.

The staged v4 dropped two things the judge weighs first: the
example character carried through three scenes, and named slots
with defaults. This revision restores both, funded by trimming
CHECK/FIX wording -- never the anchors or the seed lock -- so
the entry again proves the lock holds, not just states it.
"""

import os

# The seed lock sits before CHECK, not after FIX -- it is a setup
# step the user does before generating, so the formula reads in
# the order it is actually used.
ENTRY = (
    "PASTE verbatim; edit [slots] only: [SCENE=rainy bookshop], "
    "Noor Haddad, 34, heart face, wide-set almond dark-brown "
    "eyes one eye-width apart, straight brows, scar right brow "
    "tail, narrow upturned nose, full lower lip, mole left "
    "cheek, widow's peak, black centre-part to shoulders, "
    "olive skin, pores; matte dry-brush gouache, palette "
    "ultramarine/ochre/terracotta/cream only, 3200K key "
    "camera-left 45°, faint teal rim, low contrast, "
    "[POSE=3/4, eyes to viewer], [WARDROBE=ochre coat], "
    "[CAMERA=50mm waist-up]. SCENES, locks hold: 1 bookshop, "
    "umbrella; 2 night train, chin on hand; 3 rooftop dawn, "
    "laughing -- mole L, scar R, key L. NEVER: new "
    "face, filter, gloss, extra people, text, bad hands. SWAP "
    "Noor block = new character; style/light/palette = same "
    "series. LOCK seed + reference image; vary seed only with "
    "scene. CHECK: mole L + scar R, eyes, hairline, "
    "palette/key/rim, 5 fingers; any no = reject. FIX: drift "
    "-> mole+scar first; palette -> 4 colours; gloss -> "
    "'matte, no shine'; hands -> waist-up."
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

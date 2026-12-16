"""One formula, same face, iteration 7.

v6 locked face ratios and shadow geometry but left composition
free: a changing head size or busy background breaks a series
as surely as a drifting face. v7 locks subject scale, head
share of frame and a flat palette background, and pins jaw and
chin, the features expression changes most.
"""

import os

# Composition sits with camera, background with palette.
# Revision: CHECK gains a priority order (identity, then light,
# then palette, then hands) so a borderline render gets one
# verdict instead of an argument.
ENTRY = (
    "PASTE verbatim, edit [slots]: [SCENE=bookshop], "
    "Noor Haddad, 34, heart face, soft-square jaw, short chin, "
    "wide-set almond dark-brown eyes one eye-width apart, "
    "straight brows, scar right brow tail, narrow upturned "
    "nose one eye wide, full lower lip, mouth 1.5 eyes wide, "
    "mole left cheek, widow's peak, black centre-part, olive "
    "skin, pores; matte gouache, fine grain, soft "
    "edges, no outline, palette ultramarine/ochre/terracotta/"
    "cream only, flat wash background, 3200K key "
    "camera-left 45°, shadow right cheek, faint teal rim, low "
    "contrast, 4:5, head 1/3 frame, [POSE=3/4 to "
    "viewer], [WARDROBE=ochre coat], "
    "[CAMERA=50mm waist-up], anchors hold any expression. "
    "SCENES 1 bookshop; 2 train; 3 rooftop dawn laughing "
    "-- mole L, scar R, key L. NEVER new face/filter/gloss/"
    "people/text/bad hands. SWAP Noor = new character. LOCK "
    "seed + reference (identity high). CHECK "
    "mole L + scar R, ratios, jaw/chin, palette/key/rim, head, "
    "5 fingers, in that order; any no = reject, RETRY "
    "one variable."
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

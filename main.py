import os

ENTRY = """FACE+STYLE verbatim; edit only {slots}.
FACE Noor Haddad, 34: heart face; wide-set almond dark-brown eyes, one eye-width apart; straight brows, scar, right brow tail; narrow upturned nose; full lower lip; mole left cheek under eye; widow's peak, black centre-part, to shoulders; olive skin, pores; no filter/age shift.
STYLE+LIGHT: matte dry-brush gouache, flat; palette: ultramarine/ochre/terracotta/cream; 3200K key camera-left 45°, shadow right cheek, teal rim behind-right, low contrast; no gloss/3D/gradient.
TEMPLATE [FACE]+[STYLE]+{scene=bookshop}{pose=3/4, eyes to viewer}{wardrobe=ochre coat}{camera=50mm waist-up}; swap FACE = new character.
SCENES 1 bookshop, umbrella 2 night train, sweater, chin on hand 3 rooftop dawn, scarf, laughing - mole left, scar right, key left in all.
CHECK, fail = re-roll unchanged: mole left + scar right? eye shape/spacing? hairline? key left + teal rim? 4 colours, no palette creep? matte texture, no noise/gloss? 5-finger hands? no extra people/text?"""

out = "/output/entry.txt"
os.makedirs(os.path.dirname(out), exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))

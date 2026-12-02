import os

# Pemenang turnamen internal (364 karakter, gate 1-600):
# "Midnight Chocolate-Banana Toast" — 1 iris roti + 4 bahan pantry
# (chocolate-hazelnut spread, pisang, madu, garam laut). Menang karena
# citra lelehan cokelat yang mengilap di roti panas, ditutup twist
# manis-asin dari madu dan garam laut.
ENTRY = (
    "Midnight Chocolate-Banana Toast: Toast one thick slice of white bread "
    "until golden and crisp. Spread it thick with chocolate-hazelnut spread "
    "while the bread is still hot, so it melts glossy. Lay on slices of ripe "
    "banana, drizzle with honey, and finish with a pinch of flaky sea salt. "
    "Sweet, salty, and gooey \u2014 eat it warm over the plate, before the "
    "chocolate sets."
)


def main():
    # Penulisan entry.txt: direktori diambil dari MAKEFUN_OUTPUT_DIR
    # (default "/output"); gate karakter bounty 1-600 — ENTRY 364 karakter,
    # jadi lolos tanpa pemotongan.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

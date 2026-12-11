"""Write the DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

Standard library only, no network access. Deterministic: the entry text is
a fixed string, so repeated runs produce byte-identical output.
"""

import os

ENTRY = "MAISON ROUGE 540 — an original inspired-by blend.\n\nCONCENTRATE (10 ml, makes one 30 ml bottle): saffron tincture 10% — 1.0 ml; jasmine absolute 10% — 1.5 ml; amberwood oil 10% — 1.0 ml; ambergris accord (ambrette tincture) — 0.5 ml; fir balsam absolute — 1.0 ml; cedarwood Virginia — 1.5 ml; ambroxan 10% — 2.0 ml; oakmoss absolute 10% — 0.5 ml; ethyl maltol 10% (sugar-cane sweetness) — 1.0 ml. Total 10.0 ml.\n\nMIX: base first (cedar, fir balsam, ambroxan, oakmoss, ethyl maltol), then heart (amberwood, ambergris), then top (saffron, jasmine). Stir, cap, macerate 2 weeks in the dark, shaking daily.\n\nDILUTE: 6 ml concentrate + 24 ml perfumer's alcohol 96% = 30 ml EDP at 20%. Rest 1 more week; settled when the alcohol edge is gone and the amber-sugar drydown lasts 8+ hours.\n\nWEAR & STORE: 2 sprays on pulse points, never rub. Patch-test first; oakmoss stays at the 0.1% IFRA limit. Store cool and dark; use within 12 months. Materials: Perfumer's Apprentice, Creating Perfume, or Etsy.\n"

def validate_entry(text: str) -> str:
    """Gate: 1 to 1000 characters, not only white space, valid UTF-8."""
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, must be 1-1000")
    if not text.strip():
        raise SystemExit("entry is only white space")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()

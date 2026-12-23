"""Santal 33 at Home — an inspired-by Santal 33 DIY fragrance formula.

Writes the recipe as one UTF-8 text to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable). Deterministic, stdlib only,
no network, no file reads. The gram totals are asserted so the recipe always
adds up: top + heart + base = 10.00 g concentrate, + 40.00 g alcohol = 50.00 g.
"""

import os

ENTRY = """Santal 33 at Home — dry sandalwood, cardamom & soft leather. Makes one 50 g bottle, EDP 20%.

Top — 1.80 g: cardamom 1.00 g, violet accord 0.80 g.
Heart — 2.00 g: iris 0.80 g, papyrus 0.70 g, ambroxan 0.50 g.
Base — 6.20 g: Australian sandalwood 3.20 g, Virginia cedarwood 1.40 g, leather accord 0.80 g, musk 0.50 g, amber 0.30 g.
Concentrate 10.00 g + perfumer's alcohol 96% 40.00 g = 50.00 g.

Mix: weigh base, then heart, then top into an amber glass bottle; add the alcohol, cap and swirl gently. Macerate 4 weeks in a cool, dark cupboard, swirling every few days. Chill 1 day, filter, bottle. Rest 48 hours before wearing. Store upright, away from heat and light; best within 12 months.

Patch test: dab one drop of the diluted blend on your inner arm and wait 24 hours; stop if it reddens. Cardamom and ambroxan are potent — never wear the concentrate neat, and keep the alcohol away from flame."""

TOP = 1.00 + 0.80
HEART = 0.80 + 0.70 + 0.50
BASE = 3.20 + 1.40 + 0.80 + 0.50 + 0.30


def main() -> None:
    assert abs(TOP - 1.80) < 1e-9
    assert abs(HEART - 2.00) < 1e-9
    assert abs(BASE - 6.20) < 1e-9
    assert abs(TOP + HEART + BASE - 10.00) < 1e-9
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(ENTRY)
            break
        except OSError:
            continue
    else:
        raise OSError("no writable output directory")


if __name__ == "__main__":
    main()

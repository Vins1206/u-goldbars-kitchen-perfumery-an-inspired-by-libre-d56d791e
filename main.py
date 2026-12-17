import os

ENTRY = """Libre-Inspired Kitchen Perfume (10 g bottle)
Original inspired-by blend, not the proprietary formula.
Top: lavender oil 0.25 g, mandarin oil 0.20 g, blackcurrant bud 0.05 g, petitgrain oil 0.10 g.
Heart: lavender oil 0.20 g, orange blossom oil 0.35 g, jasmine oil 0.20 g.
Base: musk oil 0.30 g, vanilla oil 0.20 g, cedarwood oil 0.10 g, ambergris accord 0.05 g.
Carrier: perfumer's alcohol 8.00 g.
Mix: Tare a 10 ml amber spray bottle on a 0.01 g scale. Add base, heart, then top oils, then alcohol. Cap and roll gently for 1 minute.
Macerate: Keep in a dark cupboard for 14 days, rolling once daily for the first week. Strip-test on days 7 and 14 as sharp lavender softens to vanilla-musk.
Safety: Patch-test one spray inside your elbow and wait 24 hours; do not use if it itches or reddens.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()

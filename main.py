import os

ENTRY = """Stiletto Light: one 60g bottle, 15% eau de parfum, heart loudest, one-fix ladder.
Use skin-safe fragrance oils. Obey each supplier limit. Expect almond and coffee first, white flowers for hours, then a tonka and cacao drydown.
Heart: tuberose 2g, jasmine sambac 2g. Middle: coffee 1g, cacao 1g.
Base: almond 1g, tonka bean 1g, vanilla 1g. Alcohol 51g. Total 60g.
1. Tare a clean glass bottle on a kitchen scale.
2. Add base oils, then middle, then heart. Swirl one minute.
3. Rest sealed and dark 48 hours. Add alcohol, shake 30 seconds.
4. Cure 28 days in a cool dark cupboard. Shake weekly.
5. Paper-test day 7, 14, 21. Coffee shouts day 14: cure 7 more days. Heart faint day 21: add 1g jasmine sambac, cure 7 more days. One fix only.
6. Filter into a spray bottle. Label name, date, fix used.
Patch test: spray inner arm once, wait 24 hours; repeat after any fix. Red or itchy skin: wash off, do not wear. Keep from eyes, flame, children. Never spray broken skin."""


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    folder = os.path.dirname(out)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()

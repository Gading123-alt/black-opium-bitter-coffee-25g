import os

ENTRY = """Black Opium-inspired 25g, 20%; 0.01g scale, amber glass. Concentrate 5.00g: coffee absolute 0.90g (18%), vanilla absolute 1.60g (32%), jasmine absolute 0.55g (11%), orange blossom absolute 0.40g (8%), pear accord 0.35g (7%), pink pepper oil 0.15g (3%), dark patchouli oil 0.55g (11%), cedarwood oil 0.50g (10%); perfumer's alcohol 20.00g. Coffee is half the vanilla by weight yet reads bitter-dark, not cafe: absolutes hit harder. Together 50% carries it; florals/pear lift, patchouli/cedar ground it. Mix: patchouli, cedar, vanilla, coffee, jasmine/orange blossom, pear/pink pepper last. Half the alcohol, swirl, rest 10 min, add rest; cloudy? capped in warm water 10 min. Macerate dark 14 days (shake daily week 1), cure 7 untouched; filter only sediment. Pear-pepper 10 min, bitter coffee/jasmine heart, vanilla-patchouli drydown 6-8h. Too bitter: +0.10g vanilla, rest 48h. Too sweet: +0.05g coffee, rest 48h. Patch-test inner elbow 24-48h; never neat, avoid eyes/broken skin, check SDS/IFRA."""

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()

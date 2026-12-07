"""Wave 56 (R3): fn_8049572C: the row values written inside the inner loop (hoisted by the loop
optimizer into the row block) instead of row locals."""
SCORE = ["fn_8049572C"]
OLD = """        for (y = 0, srcRow = 0; y < height; y++) {
            offset = 0;
            rowBase = tilesPerRow * (y >> 2);
            lineOffset = (y & 3) << 2;
            line = src + srcRow;
            tileOffset = 0;
            for (x = 0; x < width; x++) {
                if ((x & 3) == 0) tileOffset = (rowBase + (x >> 2)) << 4;
                at = (tileOffset << 2) + ((lineOffset + (x & 3)) << 1);
                from = (u16 *)(line + offset);
"""
def v(rb, lo, ln):
    s = OLD
    if not rb:
        s = s.replace("            rowBase = tilesPerRow * (y >> 2);\n", "").replace("(rowBase + (x >> 2))", "(tilesPerRow * (y >> 2) + (x >> 2))")
    if not lo:
        s = s.replace("            lineOffset = (y & 3) << 2;\n", "").replace("(lineOffset + (x & 3))", "(((y & 3) << 2) + (x & 3))")
    if not ln:
        s = s.replace("            line = src + srcRow;\n", "").replace("(line + offset)", "(src + srcRow + offset)")
    return s
REPL = {}
for rb in (0, 1):
    for lo in (0, 1):
        for ln in (0, 1):
            if rb and lo and ln:
                continue
            REPL["rb%d_lo%d_ln%d" % (rb, lo, ln)] = [(OLD, v(rb, lo, ln))]
REPL["ln_b"] = [(OLD, v(1, 1, 0).replace("(src + srcRow + offset)", "(src + (srcRow + offset))"))]

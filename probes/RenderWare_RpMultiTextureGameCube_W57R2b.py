"""Wave 57 (R2): fn_804A6F8C - the tables' scopes (stack slots against .sdata2 order)."""
import itertools
SCORE = ["fn_804A6F8C"]
D = {"T": "u8 types[5] = {4, 6, 5, 7, 0};\n",
     "S": "u8 sizes[5] = {1, 1, 2, 2, 4};\n",
     "N": "u8 normalFrac[5] = {0, 6, 0, 14, 0};\n"}
BLK = "        " + D["T"] + "        " + D["S"] + "        " + D["N"]
TOP = "    u32 k;\n"
REPL = {}
# split between function top and the block: top letters, block letters (each in given order)
for ntop in (1, 2, 3):
    for top in itertools.permutations("TSN", ntop):
        rest = [c for c in "TSN" if c not in top]
        for blk in itertools.permutations(rest):
            name = "t%s_b%s" % ("".join(top), "".join(blk))
            REPL[name] = [(TOP, TOP + "".join("    " + D[c] for c in top)),
                          (BLK, "".join("        " + D[c] for c in blk))]

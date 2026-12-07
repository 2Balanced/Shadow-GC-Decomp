"""Wave 57 (R2): fn_804A6F8C - the three tables' declaration order (stack slots vs .sdata2 @N)."""
SCORE = ["fn_804A6F8C"]
T = "        u8 types[5] = {4, 6, 5, 7, 0};\n"
S = "        u8 sizes[5] = {1, 1, 2, 2, 4};\n"
N = "        u8 normalFrac[5] = {0, 6, 0, 14, 0};\n"
REPL = {}
import itertools
for p in itertools.permutations("TSN"):
    d = {"T": T, "S": S, "N": N}
    REPL["o_" + "".join(p)] = [(T + S + N, "".join(d[c] for c in p))]

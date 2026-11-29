"""Wave 42, RenderWare/RpCollision.c: fn_80440920, the walk's node and depth registers."""
SCORE = ["fn_80440920"]
NL = chr(10)
D = ("        R1CollSplit *split = tree->splits;" + NL + "        R1CollNode *node;" + NL +
     "        u32 depth;" + NL + "        u32 i;" + NL)
def d(order):
    names = {"s": "        R1CollSplit *split = tree->splits;", "n": "        R1CollNode *node;",
             "d": "        u32 depth;", "i": "        u32 i;"}
    return [(D, "".join(names[c] + NL for c in order))]
REPL = {"base": []}
import itertools
for p in itertools.permutations("sndi"):
    o = "".join(p)
    if o != "sndi":
        REPL[o] = d(o)

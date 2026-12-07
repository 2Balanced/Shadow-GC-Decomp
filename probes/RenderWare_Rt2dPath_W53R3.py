"""Wave 53 (R3): fn_80476510 (Rt2dPathLock): declaration orders of the expansion's locals."""
import itertools
SCORE = ["fn_80476510"]
A = """    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
        RwSList *list;
        s32 count;
        Rt2dPathNode *nodes;
"""
D = ["        RwSList *list;\n", "        s32 count;\n", "        Rt2dPathNode *nodes;\n"]
REPL = {}
for p in itertools.permutations(range(3)):
    REPL["in" + "".join(map(str, p))] = [(A, "    Rt2dPath *result = path;\n\n    if (path != 0 && path->numSegment != -1) {\n" + "".join(D[i] for i in p))]
    REPL["out" + "".join(map(str, p))] = [(A, "    Rt2dPath *result = path;\n" + "".join(D[i].replace("        ", "    ", 1) for i in p) + "\n    if (path != 0 && path->numSegment != -1) {\n")]

# round 2: each of the three at function or block scope, every order
REPL = {}
for p in itertools.permutations(range(3)):
    for mask in range(8):
        outs = "".join(D[i].replace("        ", "    ", 1) for i in p if mask >> i & 1)
        ins = "".join(D[i] for i in p if not mask >> i & 1)
        REPL["s%d_%s" % (mask, "".join(map(str, p)))] = [(A, "    Rt2dPath *result = path;\n" + outs + "\n    if (path != 0 && path->numSegment != -1) {\n" + ins)]

"""Wave 53 (R3): fn_80476510: the count as a later web (first web in the entry test)."""
import itertools
SCORE = ["fn_80476510"]
A = """    Rt2dPath *result = path;

    if (path != 0 && path->numSegment != -1) {
        RwSList *list;
        s32 count;
        Rt2dPathNode *nodes;
"""
D = ["    RwSList *list;\n", "    s32 count;\n", "    Rt2dPathNode *nodes;\n"]
REPL = {}
for p in itertools.permutations(range(3)):
    for ck, cond in (("c", "    if (path != 0 && (count = path->numSegment) != -1) {\n"),):
        REPL[ck + "".join(map(str, p))] = [(A, "    Rt2dPath *result = path;\n" + "".join(D[i] for i in p) + "\n" + cond)]

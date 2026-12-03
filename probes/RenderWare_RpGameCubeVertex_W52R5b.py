"""Wave 52 (R5): fn_80465CDC - a wide index variable narrowed at its uses."""
import itertools
SCORE = ["fn_80465CDC"]
OLD = """        u16 index = *src;
        u32 below = 0;
        u16 k;
        if (remap[index] != -1) {
            index = remap[index];
        }
        for (k = 0; k < index; k++) {
"""
REPL = {}
for t, a, b, c in itertools.product(("u32", "s32", "int"), ("(u16)index", "index"), ("(u16)remap", "remap"), ("(u16)index", "index")):
    new = """        %s index = *src;
        u32 below = 0;
        u16 k;
        if (remap[%s] != -1) {
            index = %s[%s];
        }
        for (k = 0; k < %s; k++) {
""" % (t, a, b, a, c)
    REPL["%s_%d%d%d" % (t, len(a), len(b), len(c))] = [(OLD, new)]

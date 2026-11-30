"""fn_80401FEC declaration orders (sfh.c, wave 46 c7)."""
import itertools
OLD = """    SfhHdl *h = NULL;
    SfhHdl *p;
    s32 max;
    s32 i;

    max = lbl_805DD6D4.pool.max;
    p = lbl_805DD6D4.pool.hdl;
"""
V = []
for perm in itertools.permutations(["    SfhHdl *h;", "    SfhHdl *p;", "    s32 max;", "    s32 i;"]):
    for st in ["    h = NULL;\n    max = lbl_805DD6D4.pool.max;\n    p = lbl_805DD6D4.pool.hdl;\n",
               "    max = lbl_805DD6D4.pool.max;\n    p = lbl_805DD6D4.pool.hdl;\n    h = NULL;\n"]:
        V.append("\n".join(perm) + "\n\n" + st)
ALTS = {"a": (OLD, V)}

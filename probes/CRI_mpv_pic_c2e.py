import itertools
NL = chr(10)
OLD = """    MpvIdctOut *o;
    MpvBlkOut *out;
    s32 n;
    s32 s;

    o = MpvGetIdctOut(h, 0);
    out = o->blk;
    n = 4;
"""
DECLS = ["    MpvIdctOut *o;\n", "    MpvBlkOut *out;\n", "    s32 n;\n", "    s32 s;\n"]
REPL = {}
for dp in itertools.permutations(range(4)):
    for sp in (0, 1):
        st = "    o = MpvGetIdctOut(h, 0);\n    out = o->blk;\n    n = 4;\n" if sp == 0 else "    n = 4;\n    o = MpvGetIdctOut(h, 0);\n    out = o->blk;\n"
        REPL["d%s_%d" % ("".join(map(str, dp)), sp)] = [(OLD, "".join(DECLS[i] for i in dp) + "\n" + st)]
SCORE = ["fn_803D590C"]

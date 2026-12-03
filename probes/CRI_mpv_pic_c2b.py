import itertools
NL = chr(10)
OLD = """    u32 cur;
    s32 pos;
    u32 next;
    u32 *ptr;
    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    s32 first;
"""
D = {"cur": "    u32 cur;", "next": "    u32 next;", "pos": "    s32 pos;", "ptr": "    u32 *ptr;"}
REST = """    u32 v;
    u32 t;
    s32 code;
    u32 inc;
    s32 old;
    s32 rem;
    s32 used;
    s32 first;
"""
REPL = {}
for perm in itertools.permutations(["cur", "next", "pos", "ptr"]):
    REPL["".join(x[:2] for x in perm)] = [(OLD, NL.join(D[x] for x in perm) + NL + REST)]
    REPL["f" + "".join(x[:2] for x in perm)] = [(OLD, "    s32 first;" + NL + NL.join(D[x] for x in perm) + NL + REST.replace("    s32 first;" + NL, ""))]
SCORE = ["fn_803D65F4"]

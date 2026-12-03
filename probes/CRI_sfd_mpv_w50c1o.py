SCORE = ["fn_803F7368"]
REPL = {}
DECL = """    s32 k;
    u32 c;
    u32 t;
    u8 *pos;
    s32 n1;
    s32 n2;
    s32 lim;
    u8 *p;
    s32 i;
    if (q == NULL) {
        return 1;
    }
    if (q == si->c1.data) {"""
C4 = "            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)\n"
import itertools
VARS = ["pos", "n1", "n2", "lim", "p", "i"]
TY = {"pos": "u8 *", "n1": "s32 ", "n2": "s32 ", "lim": "s32 ", "p": "u8 *", "i": "s32 "}
def mk(sub, where):
    args = ["pos", "c", "t", "n1", "n2", "lim", "p", "i"]
    a2 = [x + "b" if x in sub else x for x in args]
    c4 = "            SFD_MPV_FIND(*si, 4, tmp4, " + ", ".join(a2) + ", found4)\n"
    decl = "".join("    " + TY[x] + x + "b;\n" for x in VARS if x in sub)
    if where == "top":
        d = DECL.replace("    s32 k;\n", "    s32 k;\n" + decl, 1)
    else:
        d = DECL.replace("    s32 i;\n    if (q == NULL)", "    s32 i;\n" + decl + "    if (q == NULL)", 1)
    r = [(DECL, d), (C4, c4)]
    if "pos" in sub:
        r.append(("            SFD_MPV_FIND(*si, 4, tmp4, posb", "            SFD_MPV_FIND(*si, 4, tmp4, posb"))
        r.append(("found4)\n            if (pos == NULL || pos == q) {", "found4)\n            if (posb == NULL || posb == q) {"))
    return r
SUBS = {"all": VARS, "ip": ["i", "p"], "iplim": ["i", "p", "lim"], "nolim": ["pos", "n1", "n2", "p", "i"], "noposn": ["lim", "p", "i"], "pos": ["pos"], "posip": ["pos", "p", "i"], "lim": ["lim"], "i": ["i"], "p": ["p"]}
for k, s in SUBS.items():
    for w in ("top", "end"):
        REPL[k + "_" + w] = mk(s, w)

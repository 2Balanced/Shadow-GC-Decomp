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
C8 = """        if (code & 0x40) {
            SFD_MPV_FIND(*si, 8, tmp3, pos, c, t, n1, n2, lim, p, i, found3)"""
C4 = """        if (code & 0x48) {
            SFD_MPV_FIND(*si, 4, tmp4, pos, c, t, n1, n2, lim, p, i, found4)"""
def blk(c, names):
    d = {"pos": "u8 *pos;", "c": "u32 c;", "n1": "s32 n1;", "n2": "s32 n2;", "lim": "s32 lim;", "p": "u8 *p;", "i": "s32 i;"}
    s = "".join("            " + d[n] + "\n" for n in names)
    return c.replace(" {\n            SFD", " {\n" + s + "            SFD")
def dec(names):
    d = {"pos": "    u8 *pos;\n", "c": "    u32 c;\n", "n1": "    s32 n1;\n", "n2": "    s32 n2;\n", "lim": "    s32 lim;\n", "p": "    u8 *p;\n", "i": "    s32 i;\n"}
    s = DECL
    for n in names:
        s = s.replace(d[n], "", 1)
    return s
ALL = ["pos", "c", "n1", "n2", "lim", "p", "i"]
SETS = {"all": ALL, "ip": ["p", "i"], "iplim": ["lim", "p", "i"], "noc": ["pos", "n1", "n2", "lim", "p", "i"], "nopos": ["c", "n1", "n2", "lim", "p", "i"], "nn": ["n1", "n2", "lim", "p", "i"], "pc": ["pos", "c", "p", "i"]}
for k, names in SETS.items():
    REPL["b2_" + k] = [(DECL, dec(names)), (C8, blk(C8, names)), (C4, blk(C4, names))]

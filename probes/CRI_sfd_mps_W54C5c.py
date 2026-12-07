import itertools
SCORE = ["fn_803F2BB8"]
H = "s32 fn_803F2BB8(SfdMpsHn *hn, u8 *buf, s32 len, s32 *used, s32 *skip, s32 rest) {\n"
D0 = """    s32 code;
    s32 err;
    SfdMpsWork *w;
    s32 sjin;
    void *mps;
    u32 flags;
    s32 hlen;
    s32 n;
    s32 cnt;
    u8 *p;
    s32 pused;
    s32 res;
"""
DECL = {"code": "s32 code;", "err": "s32 err;", "w": "SfdMpsWork *w;", "sjin": "s32 sjin;", "mps": "void *mps;", "cnt": "s32 cnt;", "p": "u8 *p;"}
REST = "    u32 flags;\n    s32 hlen;\n    s32 n;\n    s32 pused;\n    s32 res;\n"
RI = "static inline s32 SfdMpsKeep(s32 r) {\n    return r;\n}\n\n"
C1 = ("        code = fn_803D4874(buf);\n        if (code == 0x80000) {", "        code = SfdMpsKeep(fn_803D4874(buf));\n        if (code == 0x80000) {")
REPL = {"base": []}
others = ["code", "sjin", "mps", "cnt", "p"]
for perm in itertools.permutations(others):
    order = list(perm) + ["err", "w"]
    d = "".join("    %s\n" % DECL[k] for k in order) + REST
    nm = "".join({"code": "c", "sjin": "s", "mps": "m", "cnt": "n", "p": "p"}[k] for k in perm)
    REPL["o_" + nm] = [(H + D0, H + d)]
    REPL["oc_" + nm] = [(H + D0, RI + H + d), C1]

# Wave 55 (C6): fn_803CDC54, the walked voice pointer numbered above the volume and the counter
# below it: the counter through a pointer with the pointer an inline local, and the loop body as
# an expanded inline.
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static void axrna_vol_all(AxrnaHn *hn, int vol) {")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
b = SRC.index("void fn_803CDC54(AxrnaHn *hn, int vol) {")
e2 = SRC.index("\n}\n", b) + 3
OLDC = SRC[b:e2]
REPL = {}
LOOPP = "    for (*pi = 0; *pi < hn->nch; (*pi)++, p++) {\n        fn_803CDB50();\n        if (*p != 0) {\n            fn_8038A358(*p, vol);\n        }\n        fn_803CDB30();\n    }\n}\n"
for dk, d in {"pd": "    void **p = hn->vc;\n", "pa": "    void **p;\n    p = hn->vc;\n"}.items():
    for sk, (sig, args) in {"hvp": ("AxrnaHn *hn, int vol, int *pi", "hn, vol, &i"), "phv": ("int *pi, AxrnaHn *hn, int vol", "&i, hn, vol"), "hpv": ("AxrnaHn *hn, int *pi, int vol", "hn, &i, vol")}.items():
        fn = "static void axrna_vol_all(" + sig + ") {\n" + d + LOOPP
        c = OLDC.replace("void fn_803CDC54(AxrnaHn *hn, int vol) {\n", "void fn_803CDC54(AxrnaHn *hn, int vol) {\n    int i;\n").replace("    axrna_vol_all(hn, vol);\n", "    axrna_vol_all(%s);\n" % args)
        REPL["cp_" + dk + sk] = [(OLDF, fn), (OLDC, c)]
# loop body as an inline
BOD = {
 "pp": ("static void axrna_vol_one(void **p, int vol) {\n    fn_803CDB50();\n    if (*p != 0) {\n        fn_8038A358(*p, vol);\n    }\n    fn_803CDB30();\n}\n\n", "axrna_vol_one(&hn->vc[i], vol)"),
 "pl": ("static void axrna_vol_one(void **vc, int vol) {\n    void **p = vc;\n    fn_803CDB50();\n    if (*p != 0) {\n        fn_8038A358(*p, vol);\n    }\n    fn_803CDB30();\n}\n\n", "axrna_vol_one(&hn->vc[i], vol)"),
 "hi": ("static void axrna_vol_one(AxrnaHn *hn, int i, int vol) {\n    fn_803CDB50();\n    if (hn->vc[i] != 0) {\n        fn_8038A358(hn->vc[i], vol);\n    }\n    fn_803CDB30();\n}\n\n", "axrna_vol_one(hn, i, vol)"),
 "hil": ("static void axrna_vol_one(AxrnaHn *hn, int i, int vol) {\n    void **p;\n    fn_803CDB50();\n    p = &hn->vc[i];\n    if (*p != 0) {\n        fn_8038A358(*p, vol);\n    }\n    fn_803CDB30();\n}\n\n", "axrna_vol_one(hn, i, vol)"),
}
for bk, (inl, call) in BOD.items():
    fn = inl + "static void axrna_vol_all(AxrnaHn *hn, int vol) {\n    int i;\n    for (i = 0; i < hn->nch; i++) {\n        " + call + ";\n    }\n}\n"
    REPL["lb_" + bk] = [(OLDF, fn)]
    # loop in the caller itself
    c = OLDC.replace("void fn_803CDC54(AxrnaHn *hn, int vol) {\n", "void fn_803CDC54(AxrnaHn *hn, int vol) {\n    int i;\n").replace("    axrna_vol_all(hn, vol);\n", "    for (i = 0; i < hn->nch; i++) {\n        " + call + ";\n    }\n")
    REPL["lc_" + bk] = [(OLDF, inl + OLDF), (OLDC, c)]
SCORE = ["fn_803CDC54"]

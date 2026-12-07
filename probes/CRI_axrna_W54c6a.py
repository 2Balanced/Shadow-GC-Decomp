import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("static void axrna_vol_all(AxrnaHn *hn, int vol) {")
e = SRC.index("\n}\n", a) + 3
OLDF = SRC[a:e]
b = SRC.index("void fn_803CDC54(AxrnaHn *hn, int vol) {")
e2 = SRC.index("\n}\n", b) + 3
OLDC = SRC[b:e2]
BODY_P = """    for (*pi = 0; *pi < hn->nch; (*pi)++) {
        fn_803CDB50();
        if (hn->vc[*pi] != 0) {
            fn_8038A358(hn->vc[*pi], vol);
        }
        fn_803CDB30();
    }
}
"""
SIGS = {
 "hvp": ("AxrnaHn *hn, int vol, int *pi", "hn, vol, &i"),
 "vhp": ("int vol, AxrnaHn *hn, int *pi", "vol, hn, &i"),
 "phv": ("int *pi, AxrnaHn *hn, int vol", "&i, hn, vol"),
 "pvh": ("int *pi, int vol, AxrnaHn *hn", "&i, vol, hn"),
 "vph": ("int vol, int *pi, AxrnaHn *hn", "vol, &i, hn"),
 "hpv": ("AxrnaHn *hn, int *pi, int vol", "hn, &i, vol"),
}
REPL = {}
for k, (sig, args) in SIGS.items():
    fn = "static void axrna_vol_all(" + sig + ") {\n" + BODY_P
    c = OLDC.replace("void fn_803CDC54(AxrnaHn *hn, int vol) {\n", "void fn_803CDC54(AxrnaHn *hn, int vol) {\n    int i;\n").replace("    axrna_vol_all(hn, vol);\n", "    axrna_vol_all(%s);\n" % args)
    REPL["p_" + k] = [(OLDF, fn), (OLDC, c)]
# plain param orders with the inline's own counter
for k, (sig, args) in {"vh": ("int vol, AxrnaHn *hn", "vol, hn")}.items():
    REPL["o_" + k] = [(OLDF, OLDF.replace("AxrnaHn *hn, int vol", sig)), (OLDC, OLDC.replace("axrna_vol_all(hn, vol)", "axrna_vol_all(%s)" % args))]
SCORE = ["fn_803CDC54"]
BODY_PV = BODY_P.replace("fn_8038A358(hn->vc[*pi], vol)", "fn_8038A358(hn->vc[*pi], *pv)")
CALLER = """void fn_803CDC54(AxrnaHn *hn, int vol) {
DECL    if (hn == 0) {
        return;
    }
    VBODY
    axrna_vol_all(ARGS);
}
"""
VB = {
 "vv": "v = MIN(vol, 0);\n    v = MAX(v, -999);\n    if (v == hn->vol) {\n        return;\n    }\n    hn->vol = v;\n",
 "vp": "vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n    if (vol == hn->vol) {\n        return;\n    }\n    hn->vol = vol;\n    v = vol;\n",
}
for dk, d in {"vi": "    int v;\n    int i;\n", "iv": "    int i;\n    int v;\n"}.items():
    for vk, vb in VB.items():
        for mode in ("ptr", "val"):
            if mode == "ptr":
                fn = "static void axrna_vol_all(AxrnaHn *hn, int *pv, int *pi) {\n" + BODY_PV
                args = "hn, &v, &i"
            else:
                fn = "static void axrna_vol_all(AxrnaHn *hn, int vol, int *pi) {\n" + BODY_P
                args = "hn, v, &i"
            c = CALLER.replace("DECL", d).replace("VBODY", vb).replace("ARGS", args)
            REPL["%s_%s_%s" % (dk, vk, mode)] = [(OLDF, fn), (OLDC, c)]

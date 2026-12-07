import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
H = "static void axrna_vol_all(AxrnaHn *hn, int vol) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
B1 = """    for (i = 0; i < hn->nch; i++, vc++) {
        fn_803CDB50();
        if (*vc != 0) {
            fn_8038A358(*vc, vol);
        }
        fn_803CDB30();
    }
}
"""
REPL = {}
for nm, decl in [("ip", "    int i;\n    void **vc = hn->vc;\n"), ("pi", "    void **vc = hn->vc;\n    int i;\n"),
                 ("ip2", "    int i;\n    void **vc;\n    vc = hn->vc;\n"), ("pi2", "    void **vc;\n    int i;\n    vc = hn->vc;\n")]:
    REPL[nm] = [(F, H + decl + B1)]
    REPL[nm + "_in"] = [(F, H.replace("static void", "static inline void") + decl + B1)]
SCORE = ["fn_803CDC54"]
REPL = {}
def body(decl, test, arg, inc):
    return H + decl + "    for (i = 0; i < hn->nch; i++, %s) {\n        fn_803CDB50();\n        if (%s != 0) {\n            fn_8038A358(%s, vol);\n        }\n        fn_803CDB30();\n    }\n}\n" % (inc, test, arg)
for dn, decl in [("ip", "    int i;\n    AxrnaHn *h = hn;\n"), ("pi", "    AxrnaHn *h = hn;\n    int i;\n")]:
    REPL["h_" + dn] = [(F, body(decl.replace("AxrnaHn *h", "char *h"), "*(void **)(h + 8)", "*(void **)(h + 8)", "h += 4"))]
    REPL["v_" + dn] = [(F, body(decl.replace("AxrnaHn *h = hn", "void **h = (void **)hn"), "h[2]", "h[2]", "h++"))]
    REPL["a_" + dn] = [(F, body(decl.replace("AxrnaHn *h = hn", "AxrnaHn *h = hn"), "h->vc[0]", "h->vc[0]", "h = (AxrnaHn *)((char *)h + 4)"))]
REPL = {}
def body2(decl, inc, varg="vol"):
    return H + decl + "    for (i = 0; i < hn->nch; %s) {\n        fn_803CDB50();\n        if (h->vc[0] != 0) {\n            fn_8038A358(h->vc[0], %s);\n        }\n        fn_803CDB30();\n    }\n}\n" % (inc, varg)
INC = {"hi": "h = (AxrnaHn *)((char *)h + 4), i++", "ih": "i++, h = (AxrnaHn *)((char *)h + 4)"}
DEC = {"ih": "    int i;\n    AxrnaHn *h = hn;\n", "hi": "    AxrnaHn *h = hn;\n    int i;\n",
       "ihv": "    int i;\n    AxrnaHn *h = hn;\n    int v = vol;\n", "vih": "    int v = vol;\n    int i;\n    AxrnaHn *h = hn;\n",
       "ivh": "    int i;\n    int v = vol;\n    AxrnaHn *h = hn;\n"}
for dn, d in DEC.items():
    for inn, inc in INC.items():
        REPL["d%s_i%s" % (dn, inn)] = [(F, body2(d, inc, "v" if "v" in dn else "vol"))]

import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "axrna.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_803CDC54(AxrnaHn *hn, int vol) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
D = {"i": "    int i;\n", "v": "    int v;\n", "h": "    AxrnaHn *h;\n"}
REPL = {}
for perm in itertools.permutations("ivh"):
    for mode in ("clampin", "assign"):
        body = "static void axrna_set_vol(AxrnaHn *hn, int vol) {\n" + "".join(D[c] for c in perm)
        if mode == "clampin":
            body += "    v = MIN(vol, 0);\n    v = MAX(v, -999);\n"
        else:
            body += "    vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n    v = vol;\n"
        body += "    if (v == hn->vol) {\n        return;\n    }\n    hn->vol = v;\n    h = hn;\n"
        body += "    for (i = 0; i < hn->nch; h = (AxrnaHn *)((char *)h + 4), i++) {\n        fn_803CDB50();\n        if (h->vc[0] != 0) {\n            fn_8038A358(h->vc[0], v);\n        }\n        fn_803CDB30();\n    }\n}\n\n"
        body += H + "    if (hn == 0) {\n        return;\n    }\n    axrna_set_vol(hn, vol);\n}\n"
        REPL["%s_%s" % (mode, "".join(perm))] = [(F, body)]
SCORE = ["fn_803CDC54"]
REPL = {}
for perm in itertools.permutations("ivh"):
    for mode in ("clampv", "clampvol"):
        body = H + "".join(D[c] for c in perm) + "    if (hn == 0) {\n        return;\n    }\n"
        if mode == "clampv":
            body += "    v = MIN(vol, 0);\n    v = MAX(v, -999);\n"
        else:
            body += "    vol = MIN(vol, 0);\n    vol = MAX(vol, -999);\n    v = vol;\n"
        body += "    if (v == hn->vol) {\n        return;\n    }\n    hn->vol = v;\n    h = hn;\n"
        body += "    for (i = 0; i < hn->nch; h = (AxrnaHn *)((char *)h + 4), i++) {\n        fn_803CDB50();\n        if (h->vc[0] != 0) {\n            fn_8038A358(h->vc[0], v);\n        }\n        fn_803CDB30();\n    }\n}\n"
        REPL["o%s_%s" % (mode, "".join(perm))] = [(F, body)]

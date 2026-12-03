import os, itertools
SCORE = ["fn_803CFF44"]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
SIG = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {"
i = src.index(SIG)
j = src.index("\n}\n", i) + 3
OLDF = src[i:j]
BODY = OLDF[len(SIG):]
P = {"hn": "SfxHn *hn", "frm": "SfxFrm *frm", "dst": "CftBuf *dst"}
REPL = {}
for perm in itertools.permutations(["hn", "frm", "dst"]):
    name = "w_" + "_".join(perm)
    inl = "static inline void sfxcnv_ChkCompoByCbFunc(%s) {%s\n" % (", ".join(P[p] for p in perm), BODY)
    REPL[name] = [(OLDF, inl + SIG + "\n    sfxcnv_ChkCompoByCbFunc(%s);\n}\n" % ", ".join(perm))]
inl = "static inline void sfxcnv_ChkCompoByCbFunc(void *h, void *f, void *d) {\n    SfxHn *hn = h;\n    SfxFrm *frm = f;\n    CftBuf *dst = d;" + BODY + "\n"
REPL["w_void"] = [(OLDF, inl + SIG + "\n    sfxcnv_ChkCompoByCbFunc(hn, frm, dst);\n}\n")]
for k in list(REPL):
    o, n = REPL[k][0]
    REPL[k + "_d"] = [(o, "#pragma inline_depth(8)\n" + n + "#pragma inline_depth(reset)\n")]
    REPL[k + "_m"] = [(o, "#pragma inline_max_size(10000)\n" + n)]
REPL["base_m"] = [(OLDF, "#pragma inline_max_size(10000)\n" + OLDF)]
REPL["base"] = [(OLDF, OLDF + "\n")]

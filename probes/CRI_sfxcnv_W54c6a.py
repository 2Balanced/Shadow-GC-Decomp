import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
SIG = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n    int mode;\n"
REPL = {}
D = {"hn": "    SfxHn *hn = a;\n", "frm": "    SfxFrm *frm = b;\n", "dst": "    CftBuf *dst = c;\n"}
for perm in itertools.permutations(["hn", "frm", "dst"]):
    REPL["L_" + "_".join(perm)] = [(SIG, "void fn_803CFF44(void *a, void *b, void *c) {\n" + "".join(D[p] for p in perm) + "    int mode;\n")]
SCORE = ["fn_803CFF44"]

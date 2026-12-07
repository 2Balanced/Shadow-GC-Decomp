# Wave 57 (C4): fn_803CFF44: scoped optimizer pragmas, and with them inline parameters that keep
# a copy (coalesced copies of the parameters add neighbours to the other two).
import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfxcnv.c"), newline="").read().replace("\r\n", "\n")
F = "void fn_803CFF44(SfxHn *hn, SfxFrm *frm, CftBuf *dst) {\n"
assert SRC.count(F) == 1
a = SRC.index(F)
e = SRC.index("\n}\n", a) + 3
FN = SRC[a:e]
REPL = {}
for p in ("opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs"):
    REPL[p] = [(FN, "#pragma %s off\n" % p + FN + "#pragma %s reset\n" % p)]
SCORE = ["fn_803CFF44"]

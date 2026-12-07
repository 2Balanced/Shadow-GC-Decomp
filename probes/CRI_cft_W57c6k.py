# Wave 57 (C6): fn_8040A630's copies (li r9,0x80; mr r10,r9) without inline functions: the inline
# forms of W57c6h match but add 24 @N temporaries (retail's 1.0f/0.0f are @108/@171, 63 apart, as
# the plain form has them). Wave 56 lever: reusing an already-used variable brings back copied
# zeros. Here the ramps reuse the r0 ramp's i/v or each other's variables.
import os, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
D0 = "    Sint32 i, v, li, lv, j, t;\n    Sint32 ht, hi, hv, h0;     /* the upper ramp has its own variables: retail colours them apart */\n"
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
UP = F[F.index("    hi = 0x80;\n"):F.index("\n}\n", F.index("    hi = 0x80;\n")) + 1]
REPL = {"base": []}
import re
def ren(s, m):
    if not m:
        return s
    return re.sub(r"\b(" + "|".join(m) + r")\b", lambda x: m[x.group(1)], s)
LOV = {"iv": {"li": "i", "lv": "v"}, "own": {}}
UPV = {"iv": {"hi": "i", "hv": "v"}, "lilv": {"hi": "li", "hv": "lv"}, "own": {}, "jt": {"hi": "j", "hv": "t"}}
for ln, lm in LOV.items():
    for un, um in UPV.items():
        if ln == "own" and un == "own":
            continue
        nf = F.replace(LO, ren(LO, lm)).replace(UP, ren(UP, um))
        REPL["L" + ln + "_U" + un] = [(F, nf)]
SCORE = ["fn_8040A630"]

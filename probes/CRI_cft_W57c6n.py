# Wave 57 (C6): fn_8040A630, variable reuse sweep. Reusing a dead variable costs one @N per
# reused variable (opt_lifetimes names the new lifetime; atn: reuse_i/reuse_v +1, opt_lifetimes
# off +0) and keeps the `lv = li` copy (W57c6k: lower ramp on i/v matches, +2). Retail's 0.0f
# function is not linked; placed between fn_8040A630 and fn_8040AB94 instead of after it, it
# takes 4 numbers back, so up to +4 here keeps every @N. Sweep the upper ramp's hi/hv over the
# function's earlier variables with the lower ramp on i/v.
import os, re, itertools
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
H = "void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {\n"
a = SRC.index(H); e = SRC.index("\n}\n", a) + 3
F = SRC[a:e]
LO = F[F.index("    li = 0x80;\n"):F.index("    hi = 0x80;\n")]
UP = F[F.index("    hi = 0x80;\n"):F.index("\n}\n", F.index("    hi = 0x80;\n")) + 1]
def ren(s, m):
    m = {k: v for k, v in m.items() if k != v}
    if not m:
        return s
    return re.sub(r"\b(" + "|".join(m) + r")\b", lambda x: m[x.group(1)], s)
REPL = {"base": []}
LOV = {"iv": {"li": "i", "lv": "v"}, "own": {}}
POOL = ["i", "v", "j", "t", "li", "lv", "hi", "hv"]
for ln, lm in LOV.items():
    for hi, hv in itertools.permutations(POOL, 2):
        if ln == "own" and (hi in ("li", "lv") or hv in ("li", "lv")) is False and hi == "hi" and hv == "hv":
            continue
        nf = F.replace(LO, ren(LO, lm)).replace(UP, ren(UP, {"hi": hi, "hv": hv}))
        REPL["L%s_%s_%s" % (ln, hi, hv)] = [(F, nf)]
SCORE = ["fn_8040A630"]

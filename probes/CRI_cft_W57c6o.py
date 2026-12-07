# Wave 57 (C6): fn_8040A630, variable reuse sweep 2 (see W57c6n): every lower-ramp (li, lv) and
# upper-ramp (hi, hv, ht, h0) assignment onto dead earlier variables with at most 4 reused
# variables (the @N budget: retail's unlinked 0.0f function before fn_8040AB94 gives 4 back).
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
ONLYLOW = os.environ.get("ONLYLOW") == "1"
LOWS = [("i", "v")] if os.environ.get("LOWIV") == "1" else [("li", "lv"), ("i", "lv"), ("li", "v"), ("i", "v"), ("v", "i"), ("v", "lv"), ("li", "i")]
for li, lv in LOWS:
    used = {"i", "v", "j", "t", li, lv} - ({"li", "lv"} if os.environ.get("LOWIV") == "1" else set())
    pool = sorted(used)
    nlow = (li != "li") + (lv != "lv")
    for hi in ["hi"] + pool:
        for hv in ["hv"] + pool:
            for ht in ["ht"] + pool:
                for h0 in ["h0"] + pool:
                    names = [hi, hv, ht, h0]
                    if len(set(names)) < 4:
                        continue
                    n = nlow + (hi != "hi") + (hv != "hv") + (ht != "ht") + (h0 != "h0")
                    if n > int(os.environ.get("NMAX", "4")) or n == 0 or ONLYLOW and n != nlow:
                        continue
                    nf = F.replace(LO, ren(LO, {"li": li, "lv": lv})).replace(UP, ren(UP, {"hi": hi, "hv": hv, "ht": ht, "h0": h0}))
                    REPL["%s.%s_%s.%s.%s.%s" % (li, lv, hi, hv, ht, h0)] = [(F, nf)]
SCORE = ["fn_8040A630"]

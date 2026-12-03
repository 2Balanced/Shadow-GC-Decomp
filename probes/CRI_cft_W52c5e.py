import os, re
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
a = SRC.index("void fn_8040A630(Uint8 *r0, Uint8 *r1, Uint8 *r2) {")
b = SRC.index("\n}\n", a) + 3
F = SRC[a:b]
def ren0(f, old, new):
    return re.sub(r"\b%s\b" % old, new, f)
cands = {"li": ["i", "j", "hi", "t", "v"], "hi": ["i", "li", "j", "t", "v", "ht"], "lv": ["v", "t"], "hv": ["v", "lv", "t"]}
SCORE = ["fn_8040A630"]
def ren(f, old, new):
    lines = f.split("\n")
    for k in (1, 2):
        decl = lines[k]
        body, _, cm = decl.partition(";")
        names = [x.strip() for x in body.replace("Sint32", "").split(",")]
        names = [x for x in names if x != old]
        lines[k] = "    Sint32 " + ", ".join(names) + ";" + cm
    return ren0("\n".join(lines), old, new)
REPL = {}
for old, news in cands.items():
    for n in news:
        REPL["%s_%s" % (old, n)] = [(F, ren(F, old, n))]
REPL["li_hi_i"] = [(F, ren(ren(F, "li", "i"), "hi", "i"))]
REPL["li_hi_j"] = [(F, ren(ren(F, "li", "j"), "hi", "j"))]

"""Wave 56 (R5): fn_804A6F8C - per lookup (8/16-bit) and per variable (v1/v2): narrow (the case
loads coalesced into a copy) or wide (u32, loads straight in, narrowed by a cast at the use)."""
import itertools
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
def body(n):
    a = src.index("static inline void GcnListTriangle%s(" % n)
    b = src.index("\n}\n", a) + 3
    return src[a:b]
B8, B16 = body("8"), body("16")
def var(B, T, w1, w2):
    s = B
    d = "    %s v2;\n    %s v1;\n" % (T, T)
    nd = ("    u32 v2;\n" if w2 else "    %s v2;\n" % T) + ("    u32 v1;\n" if w1 else "    %s v1;\n" % T)
    s = s.replace(d, nd)
    if w1: s = s.replace("v1 *", "(%s)v1 *" % T)
    if w2: s = s.replace("v2 *", "(%s)v2 *" % T)
    return s
REPL = {}
for a1, a2, b1, b2 in itertools.product((0, 1), repeat=4):
    REPL["f%d%d%d%d" % (a1, a2, b1, b2)] = [(B8, var(B8, "u8", a1, a2)), (B16, var(B16, "u16", b1, b2))]

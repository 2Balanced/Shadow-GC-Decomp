"""Wave 52 (R5): fn_804A6CDC - v1/v2 wide with narrowing at the final uses."""
import itertools
SCORE = ["fn_804A6CDC"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_804A6CDC(GcnStripTriangle")
b = src.index("\n}\n", a)
F = src[a:b]
DECL = "    u8 v2;\n    u8 v1;\n"
REPL = {}
for t1, t2, ts, tn, fin in itertools.product(("u32", "s32", "u8"), ("u32", "s32", "u8"), ("u8", "u32"), ("u8", "u32"), ("cast", "loc", "none")):
    f = F.replace(DECL, "    %s v2;\n    %s v1;\n" % (t2, t1))
    f = f.replace("u8 swap = v1;", "%s swap = v1;" % ts).replace("u8 next =", "%s next =" % tn)
    if fin == "cast":
        for k in ("pos", "uv"):
            f = f.replace("%s + v1 *" % k, "%s + (u8)v1 *" % k).replace("%s + v2 *" % k, "%s + (u8)v2 *" % k)
    elif fin == "loc":
        f = f.replace("#undef INDEX\n", "#undef INDEX\n    {\n    u8 a = v1;\n    u8 b = v2;\n", 1)
        for k in ("pos", "uv"):
            f = f.replace("%s + v1 *" % k, "%s + a *" % k).replace("%s + v2 *" % k, "%s + b *" % k)
        f = f + "\n    }"
    REPL["%s%s%s%s%s" % (t1, t2, ts, tn, fin)] = [(F, f)]

"""Wave 53 (R5): fn_804A6CDC - swap direction (temp = v2) with v1/v2 types and final narrowing."""
import itertools
SCORE = ["fn_804A6CDC"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_804A6CDC(GcnStripTriangle")
b = src.index("\n}\n", a)
F = src[a:b]
DECL = "    u8 v2;\n    u8 v1;\n"
SW = "            u8 swap = v1;\n            v1 = v2;\n            v2 = swap;\n"
REPL = {}
for t1, t2, ts, order, fin in itertools.product(("u32", "u8", "int"), ("u32", "u8", "int"), ("u8", "u32"), ("12", "21"), ("cast", "none")):
    d = "    %s v2;\n    %s v1;\n" % (t2, t1) if order == "21" else "    %s v1;\n    %s v2;\n" % (t1, t2)
    f = F.replace(DECL, d)
    f = f.replace(SW, "            %s swap = v2;\n            v2 = v1;\n            v1 = swap;\n" % ts)
    if fin == "cast":
        for k in ("pos", "uv"):
            f = f.replace("%s + v1 *" % k, "%s + (u8)v1 *" % k).replace("%s + v2 *" % k, "%s + (u8)v2 *" % k)
    REPL["%s%s%s%s%s" % (t1, t2, ts, order, fin)] = [(F, f)]

"""Wave 53 (R5): fn_804A6CDC - u32 v1/v2/next/swap (loads straight into them), narrowed into u8 locals at the end."""
import itertools
SCORE = ["fn_804A6CDC"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_804A6CDC(GcnStripTriangle")
b = src.index("\n}\n", a)
F = src[a:b]
DECL = "    u32 v0 = INDEX(i);\n    u8 v2;\n    u8 v1;\n"
SW = "            u8 swap = v1;\n            v1 = v2;\n            v2 = swap;\n"
REPL = {}
decls = {
 "A": "    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n    u8 n1;\n    u8 n2;\n",
 "B": "    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n    u8 n2;\n    u8 n1;\n",
 "C": "    u8 n1;\n    u8 n2;\n    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n",
 "D": "    u8 n2;\n    u8 n1;\n    u32 v0 = INDEX(i);\n    u32 v1;\n    u32 v2;\n",
 "E": "    u32 v0 = INDEX(i);\n    u8 n1;\n    u8 n2;\n    u32 v1;\n    u32 v2;\n",
 "F": "    u32 v0 = INDEX(i);\n    u8 n2;\n    u8 n1;\n    u32 v1;\n    u32 v2;\n",
}
for dk, asg, swt in itertools.product(decls, ("12", "21"), ("u32", "u8")):
    f = F.replace(DECL, decls[dk])
    f = f.replace(SW, "            %s swap = v2;\n            v2 = v1;\n            v1 = swap;\n" % swt)
    f = f.replace("u8 next =", "u32 next =")
    f = f.replace("#undef INDEX\n", "#undef INDEX\n" + ("    n1 = v1;\n    n2 = v2;\n" if asg == "12" else "    n2 = v2;\n    n1 = v1;\n"))
    for k in ("pos", "uv"):
        f = f.replace("%s + v1 *" % k, "%s + n1 *" % k).replace("%s + v2 *" % k, "%s + n2 *" % k)
    REPL[dk + asg + swt] = [(F, f)]

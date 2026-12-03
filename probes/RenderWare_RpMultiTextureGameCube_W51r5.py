"""Wave 51 (R5): fn_804A6CDC - v1/v2 swap: inner-branch spellings x declaration order x types."""
import itertools
SCORE = ["fn_804A6CDC"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("void fn_804A6CDC(GcnStripTriangle")
b = src.index("\n}\n", a)
F = src[a:b]
DECL = "    u8 v2;\n    u8 v1;\n"
INNER = """            if (v0 == next) {
                v1 = INDEX(i + 2);
                i++;
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
                v2 = INDEX(i + 2);
            } else {
                v1 = v2;
                v2 = next;
            }
"""
INN = {
 "base": INNER,
 "asg": INNER.replace("                v1 = INDEX(i + 2);\n                i++;\n                if (v0 == v1) {", "                i++;\n                if (v0 == (v1 = INDEX(i + 1))) {"),
 "asg2": INNER.replace("                v1 = INDEX(i + 2);\n                i++;\n                if (v0 == v1) {", "                if (v0 == (v1 = INDEX(i + 2))) {\n                    i++;").replace("                    v1 = INDEX(i + 2);\n                    i++;\n                }", "                    v1 = INDEX(i + 2);\n                }\n                i++;"),
 "swapelse": INNER.replace("                v1 = v2;\n                v2 = next;\n", "                v2 = next;\n                v1 = INDEX(i - 1);\n"),
}
DECLS = {"21": "    u8 v2;\n    u8 v1;\n", "12": "    u8 v1;\n    u8 v2;\n", "12i": "    u32 v1;\n    u32 v2;\n", "21i": "    u32 v2;\n    u32 v1;\n",
         "1i2": "    u32 v1;\n    u8 v2;\n", "2i1": "    u8 v2;\n    u32 v1;\n"}
REPL = {}
for (ik, iv), (dk, dv) in itertools.product(INN.items(), DECLS.items()):
    REPL[ik + "_" + dk] = [(F, F.replace(INNER, iv).replace(DECL, dv))]
REPL = {}
FIN = "    tri->pos[1] = pos + v1 * (tri->posSize * 3);\n"
FIN2 = "    tri->uv[1] = uv + v1 * (tri->uvSize * 2);\n"
SW = "            u8 swap = v1;\n"
for d in ("    u32 v1;\n    u8 v2;\n", "    u32 v1;\n    u32 v2;\n", "    u8 v1;\n    u32 v2;\n"):
    for fin in (0, 1):
        for sw in ("u8", "u32"):
            for el in ("v1 = v2;", "v1 = (u8)v2;"):
                f = F.replace(DECL, d).replace(SW, "            %s swap = v1;\n" % sw).replace("                v1 = v2;\n", "                %s\n" % el)
                if fin:
                    f = f.replace(FIN, FIN.replace("v1 *", "(u8)v1 *")).replace(FIN2, FIN2.replace("v1 *", "(u8)v1 *"))
                REPL["%s_%d_%s_%d" % (d.split()[0] + d.split()[2], fin, sw, len(el))] = [(F, f)]
REPL = {}
C1 = "                if (v0 == v1) {\n"
C2 = "            if (v0 == next) {\n"
C3 = "        if (v1 == v2) {\n"
NX = "            u8 next = INDEX(i + 1);\n"
alts1 = {"a": C1, "b": "                if (v1 == v0) {\n", "c": "                if ((u32)v1 == v0) {\n", "d": "                if (v0 == (u8)v1) {\n"}
alts2 = {"a": C2, "b": "            if (next == v0) {\n"}
alts3 = {"a": C3, "b": "        if (v2 == v1) {\n"}
altsn = {"a": NX, "b": "            u32 next = INDEX(i + 1);\n"}
for (k1, a1), (k2, a2), (k3, a3), (kn, an) in itertools.product(alts1.items(), alts2.items(), alts3.items(), altsn.items()):
    REPL["c" + k1 + k2 + k3 + kn] = [(F, F.replace(C1, a1).replace(C2, a2).replace(C3, a3).replace(NX, an))]
REPL = {}
IX = "#define INDEX(k) (indices[stride * (k)])\n"
ixs = {"a": IX, "b": "#define INDEX(k) ((u8)indices[stride * (k)])\n", "c": "#define INDEX(k) (*(indices + stride * (k)))\n",
       "d": "#define INDEX(k) (((u8 *)indices)[stride * (k)])\n", "e": "#define INDEX(k) ((u32)indices[stride * (k)])\n",
       "f": "#define INDEX(k) (indices[(k) * stride])\n"}
for kx, x in ixs.items():
    for d in ("    u8 v2;\n    u8 v1;\n", "    u32 v1;\n    u8 v2;\n"):
        REPL["x" + kx + d.split()[0]] = [(F, F.replace(IX, x).replace(DECL, d))]
REPL = {}
I0 = """                v1 = INDEX(i + 2);
                i++;
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
"""
ialts = {
 "late": """                v1 = INDEX(i + 2);
                if (v0 == v1) {
                    v1 = INDEX(i + 3);
                    i++;
                }
                i++;
""",
 "ip": """                i++;
                v1 = INDEX(i + 1);
                if (v0 == v1) {
                    i++;
                    v1 = INDEX(i + 1);
                }
""",
 "while": """                i++;
                while (v0 == (v1 = INDEX(i + 1)) && 0) {
                }
                if (v0 == v1) {
                    v1 = INDEX(i + 2);
                    i++;
                }
""",
}
for k, s in ialts.items():
    for d in ("    u8 v2;\n    u8 v1;\n", "    u32 v1;\n    u8 v2;\n"):
        REPL[k + d.split()[0]] = [(F, F.replace(I0, s).replace(DECL, d))]

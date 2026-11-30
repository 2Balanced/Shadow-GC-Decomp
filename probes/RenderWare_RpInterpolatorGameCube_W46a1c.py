"""Wave 46 (a1): fn_80464814 under opt_propagation off with the normals' GQR/desc as variables of their own."""
import os, itertools
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpInterpolatorGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("void fn_80464814(")
_e = _src.index("\n}\n", _a) + 3
R = _src[_a:_e]
OLDN = "    if (geometry->flags & rpGEOMETRYNORMALS) {\n        out = header->arrays[1].data;\n        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n        gqr = 0;\n"
assert OLDN in R
alts = []
for dg in ["g", "d", "dg", "gd"]:
    decl = "".join({"g": "        register u32 gqr2;\n", "d": "        RxGCVertexDesc *desc2;\n"}[c] for c in dg)
    r = R
    body = r[r.index(OLDN):]
    nb = body.replace(OLDN, "    if (geometry->flags & rpGEOMETRYNORMALS) {\n" + decl + "\n        out = header->arrays[1].data;\n        desc = *(RxGCVertexDesc **)((u8 *)geometry + lbl_805F1520);\n        gqr = 0;\n")
    if "g" in dg:
        nb = nb.replace("gqr = 0;", "gqr2 = 0;", 1).replace("            gqr = NormalFormat", "            gqr2 = NormalFormat").replace("asm { mtspr 918, gqr }", "asm { mtspr 918, gqr2 }")
    if "d" in dg:
        nb = nb.replace("        desc = *(RxGCVertexDesc", "        desc2 = *(RxGCVertexDesc", 1).replace("if (desc != NULL) {\n            gqr", "if (desc2 != NULL) {\n            gqr").replace("NormalFormat(desc->type[1], desc->size[1]", "NormalFormat(desc2->type[1], desc2->size[1]")
    alts.append(r[:r.index(OLDN)] + nb)
ALTS = {"region": (R, alts)}

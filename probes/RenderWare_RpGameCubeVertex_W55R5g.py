"""Wave 55 (R5): fn_80466194 on top of W55R5f's b_after_eq_noo. Retail's link walk forms
linkSize * offset first and then linkSize * v (operands in that order)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varC.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
C = VA[a:b]
AB = """                        u8 *a = data + v * linkSize;
                        b = data + offset * linkSize;
"""
assert C.count(AB) == 1
REPL = {"C": [(F, C)]}
for k, s in {
    "swap": "                        u8 *a;\n                        b = data + offset * linkSize;\n                        a = data + v * linkSize;\n",
    "swap_ops": "                        u8 *a;\n                        b = data + linkSize * offset;\n                        a = data + linkSize * v;\n",
    "ops": "                        u8 *a = data + linkSize * v;\n                        b = data + linkSize * offset;\n",
    "ops_b": "                        u8 *a = data + v * linkSize;\n                        b = data + linkSize * offset;\n",
}.items():
    REPL[k] = [(F, C.replace(AB, s))]

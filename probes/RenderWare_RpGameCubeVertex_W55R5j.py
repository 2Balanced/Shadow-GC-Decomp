"""Wave 55 (R5): fn_80466194 on top of build/t/varD.c (counters right). Retail's link walk loads
the stream data into the register a then takes (data is not a kept local): unnamed data reads."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varD.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
D = VA[a:b]
W = """                        u8 *data = *(u8 **)((u8 *)descriptors + link * 0x18);
                        u8 *a = data + v * linkSize;
                        b = data + j * linkSize;
"""
assert D.count(W) == 1
X = "*(u8 **)((u8 *)descriptors + link * 0x18)"
V = {
 "U1": "                        u8 *a = %s + v * linkSize;\n                        b = %s + j * linkSize;\n" % (X, X),
 "U2": "                        u8 *a;\n                        b = %s + j * linkSize;\n                        a = %s + v * linkSize;\n" % (X, X),
 "U3": "                        u8 *a = %s;\n                        b = a + j * linkSize;\n                        a += v * linkSize;\n" % X,
 "U4": "                        u8 *a = %s;\n                        b = a + j * linkSize;\n                        a = a + v * linkSize;\n" % X,
 "U5": "                        u8 *a;\n                        b = %s;\n                        a = b + v * linkSize;\n                        b += j * linkSize;\n" % X,
}
REPL = {"D": [(F, D)]}
for k, s in V.items():
    REPL[k] = [(F, D.replace(W, s))]

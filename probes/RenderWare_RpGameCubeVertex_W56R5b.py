"""Wave 56 (R5): fn_80466194's link-walk type load as a named local (colsim: the type load numbered
below the j product, i.e. at 40.5-191.5, gives retail's registers). Declaration placed at every
point of the order; the statement after data (A) or after a2 (B)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("    total = streams * vertices;", a)
DECLS = src[src.index("{\n", a) + 2:b]
lines = DECLS.splitlines(True)
OLD_A = """                    data = *(u8 **)((u8 *)descriptors + link * 0x18);
"""
NEW_A = OLD_A + """                    type = *(u32 *)((u8 *)descriptors + link * 0x18 + 4);
"""
OLD_CMP = "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + link * 0x18 + 4), a2, b2)"
NEW_CMP = "RW_ELEMENT_EQUAL(same2, type, a2, b2)"
OLD_B = """                    a2 = data + linkSize * v;
"""
NEW_B = OLD_B + """                    type = *(u32 *)((u8 *)descriptors + link * 0x18 + 4);
"""
assert OLD_A in src and OLD_CMP in src and OLD_B in src
REPL = {}
for k in range(len(lines) + 1):
    d = "".join(lines[:k] + ["    u32 type;\n"] + lines[k:])
    REPL["A%02d" % k] = [(DECLS, d), (OLD_A, NEW_A), (OLD_CMP, NEW_CMP)]
    REPL["B%02d" % k] = [(DECLS, d), (OLD_B, NEW_B), (OLD_CMP, NEW_CMP)]

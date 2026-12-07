"""Wave 55 (R5): fn_80466194 on top of W55R5e's nod (no named d). Greedy colsim on A: the link
walk's b numbered between equal and walk (declared ahead), `other` a back-end temporary (unnamed)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varNod.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
N = VA[a:b]
EQ = "                    s32 equal = 1;\n"
WK = "                    u8 *walk;\n"
OT = "                        u8 *other = (u8 *)descriptors + link * 0x18;\n                        u8 *data = *(u8 **)other;\n"
BB = "                        u8 *b = data + offset * linkSize;\n"
CMP = "RW_ELEMENT_EQUAL(same2, *(u32 *)(other + 4), a, b)"
for s in (EQ, WK, OT, BB, CMP):
    assert N.count(s) == 1, s
def b_up(f, where):
    f = f.replace(BB, "                        b = data + offset * linkSize;\n")
    if where == "after_eq":
        return f.replace(EQ, EQ + "                    u8 *b;\n")
    if where == "before_eq":
        return f.replace(EQ, "                    u8 *b;\n" + EQ)
    if where == "after_wk":
        return f.replace(WK, WK + "                    u8 *b;\n")
def no_other(f, k):
    if k == 1:
        return f.replace(OT, "                        u8 *data = *(u8 **)((u8 *)descriptors + link * 0x18);\n").replace(
            CMP, "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + link * 0x18 + 4), a, b)")
    return f.replace(OT, "                        u8 *data = *(u8 **)((u8 *)descriptors + link * 0x18);\n").replace(
            CMP, "RW_ELEMENT_EQUAL(same2, *(u32 *)(((u8 *)descriptors + link * 0x18) + 4), a, b)")
REPL = {"nod": [(F, N)]}
for w in ("after_eq", "before_eq", "after_wk"):
    REPL["b_" + w] = [(F, b_up(N, w))]
    REPL["b_" + w + "_noo"] = [(F, no_other(b_up(N, w), 1))]
    REPL["b_" + w + "_noo2"] = [(F, no_other(b_up(N, w), 2))]
REPL["noo"] = [(F, no_other(N, 1))]
REPL["noo2"] = [(F, no_other(N, 2))]

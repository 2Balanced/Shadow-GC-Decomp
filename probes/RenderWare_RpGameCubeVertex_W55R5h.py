"""Wave 55 (R5): fn_80466194 on top of W55R5f's b_after_eq_noo (build/t/varC.c). colsim: the link
walk's stream address (descriptors + link * 0x18) is a CSE temporary in ours (v57) and a back-end
temporary in retail: spellings of the type and data reads that the front end does not share."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varC.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
C = VA[a:b]
DATA = "u8 *data = *(u8 **)((u8 *)descriptors + link * 0x18);"
TYPE = "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + link * 0x18 + 4), a, b)"
assert C.count(DATA) == 1 and C.count(TYPE) == 1
V = {
 "T1": ("u8 *data = ((u8 **)descriptors)[link * 6];", "RW_ELEMENT_EQUAL(same2, ((u32 *)descriptors)[link * 6 + 1], a, b)"),
 "T2": (DATA, "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + 4 + link * 0x18), a, b)"),
 "T3": (DATA, "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + (link * 0x18 + 4)), a, b)"),
 "T4": (DATA, "RW_ELEMENT_EQUAL(same2, ((u32 *)descriptors)[link * 6 + 1], a, b)"),
 "T5": ("u8 *data = ((u8 **)descriptors)[link * 6];", TYPE),
 "T6": (DATA, "RW_ELEMENT_EQUAL(same2, ((u32 *)((u8 *)descriptors + link * 0x18))[1], a, b)"),
 "T7": ("u8 *data = ((u8 **)((u8 *)descriptors + link * 0x18))[0];", TYPE),
 "T8": (DATA, "RW_ELEMENT_EQUAL(same2, *(u32 *)(link * 0x18 + (u8 *)descriptors + 4), a, b)"),
}
REPL = {"C": [(F, C)]}
for k, (d, t) in V.items():
    REPL[k] = [(F, C.replace(DATA, d).replace(TYPE, t))]
REPL["C_cse_off"] = [(F, "#pragma opt_common_subs off\n" + C + "#pragma opt_common_subs reset\n")]

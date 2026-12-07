"""Wave 55 (R5): fn_80466194 on top of W55R5d's A (result declared after the loop values: retail's
r31 and parameter registers). colsim wants `d` numbered above the strength-reduced values (a back
end temporary, index ~71+): the per-vertex copy without a named variable."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
VA = open("build/t/varA.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = VA.index("u32 *fn_80466194(")
b = VA.index("\n}\n", a) + 3
A = VA[a:b]
X = "((u8 *)descriptors + i * 0x18)"
D_DECL = "    u8 *d;\n"
D_SET = "            d = ((u8 *)descriptors + i * 0x18);\n"
for s in (D_DECL, D_SET):
    assert A.count(s) == 1
def nod(f, expr):
    f = f.replace(D_DECL, "").replace(D_SET, "")
    f = f.replace("*(u8 **)d", "*(u8 **)" + expr).replace("walk = d;", "walk = " + expr + ";")
    return f
REPL = {"A": [(F, A)]}
REPL["nod"] = [(F, nod(A, X))]
REPL["nod_paren"] = [(F, nod(A, "((u8 *)descriptors + i * 0x18)"))]
REPL["nod_arr"] = [(F, nod(A, "(&((u8 *)descriptors)[i * 0x18])"))]
# keep the walk start named only
B = A.replace(D_SET, "").replace("*(u8 **)d", "*(u8 **)" + X).replace("walk = d;", "walk = " + X + ";")
REPL["nod_keepdecl"] = [(F, B)]
# d assigned after the offset loop starts? (inside the candidate loop)
C = A.replace(D_SET, "").replace("                if (v == offset) continue;\n",
    "                if (v == offset) continue;\n                d = ((u8 *)descriptors + i * 0x18);\n")
REPL["d_inner"] = [(F, C)]

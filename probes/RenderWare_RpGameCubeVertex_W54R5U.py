"""Wave 54 (R5): fn_80466194 registers, round 3 - colsim's greedy path: j numbered after the
strength-reduced values (a later web of the dead `offset`), the link walk's stream pointer not a
named local, the result numbered below the block locals."""
import itertools, re
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
OTHER = """                            u8 *other = (u8 *)descriptors + link * 0x18;
                            u8 *data = *(u8 **)other;
"""
NOOTHER = "                            u8 *data = *(u8 **)((u8 *)descriptors + link * 0x18);\n"
TYPE_OLD = "RW_ELEMENT_EQUAL(same2, *(u32 *)(other + 4), a, b)"
TYPE_NEW = "RW_ELEMENT_EQUAL(same2, *(u32 *)((u8 *)descriptors + link * 0x18 + 4), a, b)"
def other(f):
    return f.replace(OTHER, NOOTHER).replace(TYPE_OLD, TYPE_NEW)
def joff(f):
    f = f.replace("                u32 j;\n", "")
    return re.sub(r"\bj\b", "offset", f)
def jtop(f):
    f = f.replace("                u32 j;\n", "")
    return f.replace("    u32 offset;\n    u32 i;\n", "    u32 offset;\n    u32 i;\n    u32 j;\n")
def jtop0(f):
    f = f.replace("                u32 j;\n", "")
    return f.replace("    u32 total = streams * vertices;\n", "    u32 j;\n    u32 total = streams * vertices;\n")
def rlast(f):
    f = f.replace("    u32 *result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);\n", "")
    return f.replace("    u32 offset;\n    u32 i;\n", "    u32 offset;\n    u32 i;\n    u32 *result;\n").replace(
        "    if (result == NULL) return NULL;\n", "    result = (u32 *)RwMalloc(headerBytes + total * 4, 0x3050D);\n    if (result == NULL) return NULL;\n")
OPTS = {"other": other, "joff": joff, "jtop": jtop, "jtop0": jtop0, "rlast": rlast}
REPL = {}
for k in range(1, 4):
    for combo in itertools.combinations(sorted(OPTS), k):
        if sum(c.startswith("j") for c in combo) > 1:
            continue
        f = F
        for c in combo:
            f = OPTS[c](f)
        REPL["+".join(combo)] = [(F, f)]

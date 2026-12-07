"""Wave 54 (R5): fn_80466194 registers - retail colours the switch values (size, equal) and the
compared addresses after the loop's strength-reduced pointers, as named locals would be: the
element-size and element-compare switches written as statement macros assigning named locals."""
import itertools
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("u32 *fn_80466194(")
b = src.index("\n}\n", a) + 3
F = src[a:b]
MAC = """#define RW_ELEMENT_SIZE(out, type) \
    switch (type) { \
    case 1: out = 1; break; \
    case 2: out = 2; break; \
    case 3: out = 3; break; \
    case 4: out = 4; break; \
    case 6: out = 4; break; \
    case 7: out = 8; break; \
    case 8: out = 12; break; \
    case 9: out = 16; break; \
    case 10: out = 4; break; \
    default: out = 0; break; \
    }
#define RW_ELEMENT_EQUAL(out, type, a, b) \
    switch (type) { \
    case 1: out = *(a) == *(b); break; \
    case 2: out = *(const u16 *)(a) == *(const u16 *)(b); break; \
    case 3: out = (a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]; break; \
    case 4: out = *(const u32 *)(a) == *(const u32 *)(b); break; \
    case 6: out = *(const u32 *)(a) == *(const u32 *)(b); break; \
    case 7: out = *(const u32 *)(a) == *(const u32 *)(b) && \
                  *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4); break; \
    case 8: out = *(const u32 *)(a) == *(const u32 *)(b) && \
                  *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4) && \
                  *(const u32 *)((a) + 8) == *(const u32 *)((b) + 8); break; \
    case 9: out = *(const u32 *)(a) == *(const u32 *)(b) && \
                  *(const u32 *)((a) + 4) == *(const u32 *)((b) + 4) && \
                  *(const u32 *)((a) + 8) == *(const u32 *)((b) + 8) && \
                  *(const u32 *)((a) + 12) == *(const u32 *)((b) + 12); break; \
    case 10: out = *(const u32 *)(a) == *(const u32 *)(b); break; \
    default: out = 0; break; \
    }

"""
SZ0 = "        u32 size = rwElementSize(*(u32 *)(((u8 *)descriptors + i * 0x18) + 4));\n"
assert SZ0 in F
SZ1 = "        u32 size;\n"
SZ1b = "        RW_ELEMENT_SIZE(size, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4))\n"
EQ0 = """                    if (!rwElementEqual(*(u32 *)(((u8 *)descriptors + i * 0x18) + 4), *(u8 **)d + v * size,
                                        *(u8 **)d + j * size))
                        continue;
"""
assert EQ0 in F
EQ1 = """                    {
                        u8 *a = *(u8 **)d + v * size;
                        u8 *b = *(u8 **)d + j * size;
                        s32 same;
                        RW_ELEMENT_EQUAL(same, *(u32 *)(((u8 *)descriptors + i * 0x18) + 4), a, b)
                        if (!same) continue;
                    }
"""
DECL_V = "        u32 v;\n        u8 *d;\n"
assert DECL_V in F
REPL = {}
def mk(sz, eq, szpos):
    f = F
    if sz:
        if szpos == "first":
            f = f.replace(SZ0, SZ1 + DECL_V.replace("        u32 v;\n", "        u32 v;\n", 1)).replace(DECL_V + DECL_V, DECL_V)
            f = f.replace(SZ1 + DECL_V, SZ1 + DECL_V + SZ1b, 1)
        else:
            f = f.replace(SZ0, "").replace(DECL_V, DECL_V + SZ1 + SZ1b, 1)
    if eq:
        f = f.replace(EQ0, EQ1)
    return f
for sz, eq in itertools.product((0, 1), (0, 1)):
    for szpos in ("first", "last"):
        if not sz and szpos == "last":
            continue
        if not sz and not eq:
            continue
        REPL["s%d_e%d_%s" % (sz, eq, szpos)] = [(F, MAC + mk(sz, eq, szpos))]
# round 2: the && cases without the copy of the condition's value
import re as _re
def andform(mac, style):
    k = mac.index("#define RW_ELEMENT_EQUAL")
    return mac[:k] + andform1(mac[k:], style)
def andform1(mac, style):
    m = mac
    if style == "ifelse":
        m = m.replace("case 3: out = (a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]; break;",
                      "case 3: if ((a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]) out = 1; else out = 0; break;")
        for n in ("7", "8", "9"):
            i0 = m.index("case %s: out = " % n)
            i1 = m.index("break;", i0)
            cond = m[i0 + len("case %s: out = " % n):i1].rstrip().rstrip(";")
            m = m[:i0] + "case %s: if (%s) out = 1; else out = 0; " % (n, cond) + m[i1:]
    elif style == "zero":
        m = m.replace("case 3: out = (a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]; break;",
                      "case 3: out = 0; if ((a)[0] == (b)[0] && (a)[1] == (b)[1] && (a)[2] == (b)[2]) out = 1; break;")
        for n in ("7", "8", "9"):
            i0 = m.index("case %s: out = " % n)
            i1 = m.index("break;", i0)
            cond = m[i0 + len("case %s: out = " % n):i1].rstrip().rstrip(";")
            m = m[:i0] + "case %s: out = 0; if (%s) out = 1; " % (n, cond) + m[i1:]
    return m
for style in ("ifelse", "zero"):
    for k in ("s0_e1_first", "s1_e1_last", "s1_e1_first"):
        (old, new), = REPL[k]
        REPL["%s_%s" % (k, style)] = [(old, new.replace(MAC, andform(MAC, style)))]

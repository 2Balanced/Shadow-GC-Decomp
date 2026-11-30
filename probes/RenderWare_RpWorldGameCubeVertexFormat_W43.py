"""Wave 43: fn_8046FF34's variable masks (retail shifts the mask in the register of its constant:
li r6,2 / slw r6,r6,r0), as an inline function or a named mask."""
import os

SCORE = ["fn_8046FF34", "fn_8046FC50", "fn_8046F6CC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpWorldGameCubeVertexFormat.c"),
            encoding="utf-8").read()
M0 = ("#define SET_FIELD(reg, mask, value) \\\n    do {                            \\\n        (reg) &= ~(mask);           \\\n"
      "        (reg) |= (value) & (mask);  \\\n    } while (0)\n")
assert M0 in _src, "macro"
F1 = ("static void SetField(u32 *reg, u32 mask, u32 value) {\n    *reg &= ~mask;\n    *reg |= value & mask;\n}\n"
      "#define SET_FIELD(reg, mask, value) SetField(&(reg), (mask), (value))\n")
F2 = M0.replace("    do {                            \\\n", "    do {                            \\\n        u32 m_ = (mask);            \\\n").replace("~(mask)", "~m_").replace("& (mask)", "& m_")
C0 = "        SET_FIELD(desc->vcdLo, 2 << (attr - GX_VA_TEX0MTXIDX), type << attr);\n"
C1 = "        SET_FIELD(desc->vcdLo, 0x6000 << (attr - GX_VA_CLR0), type << (attr + 2));\n"
assert C0 in _src and C1 in _src
REPL = {
    "cur": [],
    "fn": [(M0, F1)],
    "local": [(M0, F2)],
    "case_local": [(C0, "        {\n            u32 mask = 2 << (attr - GX_VA_TEX0MTXIDX);\n\n            SET_FIELD(desc->vcdLo, mask, type << attr);\n        }\n"),
                   (C1, "        {\n            u32 mask = 0x6000 << (attr - GX_VA_CLR0);\n\n            SET_FIELD(desc->vcdLo, mask, type << (attr + 2));\n        }\n")],
    "case_local_u": [(C0, "        {\n            u32 mask = 2;\n\n            mask <<= attr - GX_VA_TEX0MTXIDX;\n            SET_FIELD(desc->vcdLo, mask, type << attr);\n        }\n"),
                     (C1, "        {\n            u32 mask = 0x6000;\n\n            mask <<= attr - GX_VA_CLR0;\n            SET_FIELD(desc->vcdLo, mask, type << (attr + 2));\n        }\n")],
}

# round 2: the function form with mask & value, and the texture count's locals
F3 = F1.replace("*reg |= value & mask;", "*reg |= mask & value;")
CT0 = "        u32 i = 8;                              \\\n        u32 num = 0;                            \\\n"
CT1 = "        u32 num = 0;                            \\\n        u32 i = 8;                              \\\n"
assert CT0 in _src
REPL2 = {"fn": [(M0, F1)], "fn_mv": [(M0, F3)], "fn_mv_ct": [(M0, F3), (CT0, CT1)], "fn_ct": [(M0, F1), (CT0, CT1)]}
if os.environ.get("ROUND2"):
    REPL = REPL2

# round 3: only the first texture's count declares the counter after the count
T0C = "    case GX_VA_TEX0:\n        SET_FIELD(desc->vcdHi, 3 << 0, type << 0);\n        COUNT_TEX();\n"
assert T0C in _src
CTM = _src[_src.index("#define COUNT_TEX()"):_src.index("    } while (0)\n", _src.index("#define COUNT_TEX()")) + len("    } while (0)\n")]
CTM2 = CTM.replace("#define COUNT_TEX()", "#define COUNT_TEX_FIRST()").replace(CT0, CT1)
REPL3 = {"fn_mv": [(M0, F3)],
         "t0": [(M0, F3), (CTM, CTM + CTM2), (T0C, T0C.replace("COUNT_TEX();", "COUNT_TEX_FIRST();"))]}
if os.environ.get("ROUND3"):
    REPL = REPL3

# round 4: the first texture's count with its assignments in retail's order
BSL = chr(92)
NL = chr(10)
CT2 = "".join(l.ljust(48) + BSL + NL for l in ["        u32 num;", "        u32 i;", "        i = 8;", "        num = 0;"])
CTM3 = CTM.replace("#define COUNT_TEX()", "#define COUNT_TEX_FIRST()").replace(CT0, CT2)
REPL4 = {"t0b": [(M0, F3), (CTM, CTM + CTM3), (T0C, T0C.replace("COUNT_TEX();", "COUNT_TEX_FIRST();"))]}
if os.environ.get("ROUND4"):
    REPL = REPL4


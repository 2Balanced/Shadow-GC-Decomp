"""Wave 56 (R5): W56R5c 'all' plus the position's scale through the same inline (pos)."""
import re
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
ANCH = "/* Writes a display list for `numIndices` vertices"
pat = re.compile(r"\(f32\)\((\(1 << .*?\) & 0x1F|1 << \(\(desc->vatA >> 25\) & 0x1F\)|\(1 << desc->vatC\) & 0x1F)\)\);")
found = pat.findall(src)
I1 = "static inline f32 rwToF32(s32 v) {\n    return (f32)v;\n}\n"
BASE = [(ANCH, I1 + ANCH)] + [("(f32)(%s));" % f, "rwToF32(%s));" % f) for f in found]
REPL = {"all": BASE, "pos": BASE + [("(f32)(1 << ((desc->vatA >> 4) & 0x1F)));", "rwToF32(1 << ((desc->vatA >> 4) & 0x1F)));")]}

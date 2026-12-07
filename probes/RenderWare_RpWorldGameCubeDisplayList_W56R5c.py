"""Wave 56 (R5): fn_8046E594 TEX direct blocks - the scale as an inline function's float result.
Its return copy (fmr f1) is deleted by the allocator, which sends the block through the
post-allocation scheduler: retail's `stw 0x43300000` before `li r3,1` (W56R5b inl3: TEX1 6 -> 4
rows).  Applied to TEX0..TEX7 (all), without TEX4 (no4), and as a plain int-to-float inline."""
import re
SCORE = ["fn_8046E594"]
src = open("src/RenderWare/RpWorldGameCubeDisplayList.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
ANCH = "/* Writes a display list for `numIndices` vertices"
pat = re.compile(r"\(f32\)\((\(1 << .*?\) & 0x1F|1 << \(\(desc->vatA >> 25\) & 0x1F\)|\(1 << desc->vatC\) & 0x1F)\)\);")
found = pat.findall(src)
assert len(found) == 8, found
def mk(inl, call, skip=()):
    rep = [(ANCH, inl + ANCH)]
    for i, f in enumerate(found):
        if i in skip:
            continue
        rep.append(("(f32)(%s));" % f, call(f) + ");"))
    return rep
I1 = "static inline f32 rwToF32(s32 v) {\n    return (f32)v;\n}\n"
REPL = {}
REPL["all"] = mk(I1, lambda f: "rwToF32(%s)" % f)
REPL["no4"] = mk(I1, lambda f: "rwToF32(%s)" % f, skip=(4,))
REPL["no04"] = mk(I1, lambda f: "rwToF32(%s)" % f, skip=(0, 4))
I2 = "static inline f32 rwToF32(u32 v) {\n    return (f32)(s32)v;\n}\n"
REPL["u_no4"] = mk(I2, lambda f: "rwToF32(%s)" % f, skip=(4,))

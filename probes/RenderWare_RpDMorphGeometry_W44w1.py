"""Wave 44 (agent w1), RenderWare/RpDMorphGeometry. fn_80442C24: the frame allocation. g7's `s32` (the size as a signed variable) and `dbl` are zero
rows; g6's function-pointer, hint-variable and store-target shapes all leave the 6 rows.

Each section below is one table as it was run with the agent's one-process harness (the same
REPL shape tools/pprobe.py reads: name -> [(old, new), ...]). The anchors are the source as it
stood when the section was run; a section whose anchors are gone is skipped, not an error.
"""
import itertools

SRC = open("src/RenderWare/RpDMorphGeometry.c", newline="").read().replace("\r\n", "\n")
REPL = {}
SCORE = []


def _section(name, text):
    ns = {"SRC": SRC, "itertools": itertools}
    try:
        exec(text, ns)
    except Exception:  # the section's anchors are no longer in the source
        return
    for key, pairs in ns.get("V", {}).items():
        REPL[name + "_" + key] = pairs
    for sym in ns.get("SYMS", []):
        if sym not in SCORE:
            SCORE.append(sym)


_section('g6', r'''
D = "    u32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n"
A = "    size = numFrames;\n"
B = "    size *= sizeof(R1DMorphFrame);\n"
C = "    interpolator = &animation->m_interpolators[index];\n"
M = "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n"
CUR = D + A + B + C + M
FT = "void *(*fn)(u32, u32)"
FNL = "    fn = (void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108);\n"
ML = "    mf = (u32 *)(lbl_805F15B4 + 0x108);\n"
CALLF = "    interpolator->m_frames = (R1DMorphFrame *)fn(size, 0x30122);\n"
CALLM = "    interpolator->m_frames = (R1DMorphFrame *)((void *(*)(u32, u32))mf[0])(size, 0x30122);\n"
CALLFT = "    interpolator->m_frames = (R1DMorphFrame *)fn(size, tag);\n"
V = {
 "fn_first": [(CUR, D + "    " + FT + ";\n" + FNL + A + B + C + CALLF)],
 "fn_mid": [(CUR, D + "    " + FT + ";\n" + A + B + FNL + C + CALLF)],
 "fn_late": [(CUR, D + "    " + FT + ";\n" + A + B + C + FNL + CALLF)],
 "mf_first": [(CUR, D + "    u32 *mf;\n" + ML + A + B + C + CALLM)],
 "mf_late": [(CUR, D + "    u32 *mf;\n" + A + B + C + ML + CALLM)],
 "fn_first_tag": [(CUR, D + "    " + FT + ";\n    u32 tag;\n" + FNL + "    tag = 0x30122;\n" + A + B + C + CALLFT)],
 "fn_first_tag2": [(CUR, D + "    " + FT + ";\n    u32 tag;\n" + FNL + "    tag = 0x30000;\n" + A + B + C + "    tag += 0x122;\n" + CALLFT)],
 "tag_split": [(CUR, D + "    u32 tag;\n    tag = 0x30000;\n" + A + B + C + "    tag += 0x122;\n" + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, tag);\n")],
 "tag_split_or": [(CUR, D + "    u32 tag;\n    tag = 0x30000;\n" + A + B + C + "    tag |= 0x122;\n" + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, tag);\n")],
 "tag_arg": [(CUR, D + "    u32 tag;\n    tag = 0x30000;\n" + A + B + C + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, tag += 0x122);\n")],
 "lhs_tmp": [(CUR, D + "    void *mem;\n" + A + B + C + "    mem = rwAlloc(size, 0x30122);\n    interpolator->m_frames = (R1DMorphFrame *)mem;\n")],
 "lhs_tmp2": [(CUR, D + "    R1DMorphFrame *mem;\n" + A + B + "    mem = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n" + C + "    interpolator->m_frames = mem;\n")],
 "lhs_direct": [(CUR, D + A + B + C + "    animation->m_interpolators[index].m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n")],
}
''')

_section('g7', r'''
D = "    u32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n"
A = "    size = numFrames;\n"
B = "    size *= sizeof(R1DMorphFrame);\n"
C = "    interpolator = &animation->m_interpolators[index];\n"
M = "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(size, 0x30122);\n"
CUR = D + A + B + C + M
E = "numFrames * sizeof(R1DMorphFrame)"
V = {
 "dbl": [(CUR, D + "    size = " + E + ";\n" + C + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(" + E + ", 0x30122);\n")],
 "dbl2": [(CUR, D + C + "    size = " + E + ";\n" + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(" + E + ", 0x30122);\n")],
 "dbl3": [(CUR, D + A + B + C + "    interpolator->m_frames = (R1DMorphFrame *)rwAlloc(sizeof(R1DMorphFrame) * numFrames, 0x30122);\n")],
 "vol": [(CUR, "    volatile u32 vs;\n" + D + A + B + C + M)],
 "s32": [(CUR, "    s32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n" + A + B + C + M)],
 "s32b": [(CUR, "    s32 size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n" + "    size = numFrames * sizeof(R1DMorphFrame);\n" + C + M)],
 "szt": [(CUR, "    unsigned long size;\n    R1DMorphInterpolator *interpolator;\n    u32 i;\n" + A + B + C + M)],
}
''')

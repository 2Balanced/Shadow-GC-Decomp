"""Wave 54 (R4): fn_80444088 at 2 rows: retail's entry block loads src->m_geometry from r4 before
copying src into r27 (the block rescheduled after allocation, or the copy made later)."""
SCORE = ["fn_80444088"]
import re as _re
_s = open("src/RenderWare/RpDMorph.c").read()
OLD = _re.search(r"void \*fn_80444088\(R1Atomic \*dst, const R1Atomic \*src\) \{\n.*?\n}\n", _s, _re.S).group(0)
SD = "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n"
REPL = {}
# A: src reused for its data
A = OLD.replace("    const R1DMorphAtomicData *srcData;\n", "").replace(SD, "            src = (const R1Atomic *)((const u8 *)src + lbl_805F1430);\n").replace("srcData->", "((const R1DMorphAtomicData *)src)->")
REPL["A"] = [(OLD, A)]
# B: a copy of src made after the geometry load
for pos in ("first", "aftertest"):
    B = OLD.replace("void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n", "void *fn_80444088(R1Atomic *dst, const R1Atomic *srcAtomic) {\n    const R1Atomic *src;\n")
    if pos == "first":
        B = B.replace("    if (src->m_geometry != NULL) {\n", "    src = srcAtomic;\n    if (srcAtomic->m_geometry != NULL) {\n")
    else:
        B = B.replace("    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n", "    if (srcAtomic->m_geometry != NULL) {\n        src = srcAtomic;\n        count = fn_80443A54(srcAtomic->m_geometry);\n")
    REPL["B_" + pos] = [(OLD, B)]
# C: geometry read into a local first
C = OLD.replace("    u32 count;\n", "    u32 count;\n    void *geometry;\n", 1).replace("    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n", "    geometry = src->m_geometry;\n    if (geometry != NULL) {\n        count = fn_80443A54(geometry);\n")
REPL["C"] = [(OLD, C)]
G0 = "    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n"
for nm, (decl, body) in {
    "Cu32": ("    u32 geometry;\n", "    geometry = (u32)src->m_geometry;\n    if (geometry != 0) {\n        count = fn_80443A54((const void *)geometry);\n"),
    "Cgeo": ("    R1Geometry *geometry;\n", "    geometry = src->m_geometry;\n    if (geometry != NULL) {\n        count = fn_80443A54(geometry);\n"),
    "Ccv": ("    const void *geometry;\n", "    if ((geometry = src->m_geometry) != NULL) {\n        count = fn_80443A54(geometry);\n"),
    "Ccnt": ("", "    if (src->m_geometry != NULL) {\n        count = fn_80443A54(src->m_geometry);\n"),
}.items():
    for lt in ("", "_lt"):
        v = OLD.replace("    u32 count;\n", "    u32 count;\n" + decl, 1).replace(G0, body)
        r = [(OLD, v)]
        if lt:
            r.append(("void *fn_80444088(R1Atomic *dst", "#pragma opt_lifetimes off\nvoid *fn_80444088(R1Atomic *dst"))
        REPL[nm + lt] = r
for nm, d in {"cnt0": ("    u32 count;\n", "    u32 count = 0;\n"), "size0": ("    u32 size;\n", "    u32 size = 0;\n"),
              "bytes0": ("    u32 bytes;\n", "    u32 bytes = 0;\n"), "dd0": ("    R1DMorphAtomicData *dstData;\n", "    R1DMorphAtomicData *dstData = NULL;\n"),
              "sd0": ("    const R1DMorphAtomicData *srcData;\n", "    const R1DMorphAtomicData *srcData = NULL;\n")}.items():
    REPL[nm] = [(OLD, OLD.replace(*d))]
for k in ("cnt0", "size0", "bytes0", "dd0", "sd0"):
    v = REPL[k][0][1]
    REPL[k + "_da"] = [(OLD, v.replace("    return dst;\n}\n", "    return dst;\n#pragma opt_dead_assignments off\n}\n#pragma opt_dead_assignments reset\n"))]
    REPL[k + "_dab"] = [(OLD, "#pragma opt_dead_assignments off\n" + v + "#pragma opt_dead_assignments reset\n")]

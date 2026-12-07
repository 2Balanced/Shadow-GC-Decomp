"""Wave 56 (R6): fn_8044F9E4 - SkinNumGeometryArrays' texture-set count as the caller's local reached
through a pointer, as its counter j is (colsim: the count wants a number below the unrolled loop's
remainder, i.e. outside the expansion's band)."""
SCORE = ["fn_8044F9E4"]
NG0 = """static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j) {
    u32 flags = geometry->flags;
    u32 n = 1;

    if (flags & 0x10) {
        n++;
    }
    if (flags & 8) {
        n++;
    }
    if (flags & 0x84) {
        s32 count = geometry->numTexCoordSets;

        for (*j = 0; *j < count; (*j)++) {
            n++;
        }
    }
    return n;
}
"""
NG1 = """static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j, s32 *count) {
    u32 flags = geometry->flags;
    u32 n = 1;

    if (flags & 0x10) {
        n++;
    }
    if (flags & 8) {
        n++;
    }
    if (flags & 0x84) {
        *count = geometry->numTexCoordSets;

        for (*j = 0; *j < *count; (*j)++) {
            n++;
        }
    }
    return n;
}
"""
D0 = "    s32 j; /* SkinNumGeometryArrays' counter */\n"
C1 = "SkinNumGeometryArrays(geometry, &j)].data"
C2 = "        n = SkinNumGeometryArrays(geometry, &j);\n"
DECL = {"after": D0 + "    s32 count;\n", "before": "    s32 count;\n" + D0,
        "last": None}
REPL = {}
for k, d in DECL.items():
    r = [(NG0, NG1), (C1, "SkinNumGeometryArrays(geometry, &j, &count)].data"),
         (C2, "        n = SkinNumGeometryArrays(geometry, &j, &count);\n")]
    if d:
        r.append((D0, d))
    else:
        r.append(("    u16 *slots;\n\n    instSize = 0;", "    u16 *slots;\n    s32 count;\n\n    instSize = 0;"))
    REPL["c_" + k] = r

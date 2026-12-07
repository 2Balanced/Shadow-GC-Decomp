"""Wave 56 (R6): fn_8044F9E4 - SkinNumGeometryArrays' count and n in other forms (colsim on the traced
graph: n and the count both want numbers between the counter's webs and the unrolled loop's
remainder, i.e. optimizer values, not expansion locals)."""
SCORE = ["fn_8044F9E4"]
exec(open("probes/RenderWare_RpSkinGameCube_W56R6e.py").read().split("NG1 =")[0])
LOOP0 = """    if (flags & 0x84) {
        s32 count = geometry->numTexCoordSets;

        for (*j = 0; *j < count; (*j)++) {
            n++;
        }
    }
"""
NGS = {
 "direct": NG0.replace(LOOP0, """    if (flags & 0x84) {
        for (*j = 0; *j < geometry->numTexCoordSets; (*j)++) {
            n++;
        }
    }
"""),
 "direct_s32": NG0.replace(LOOP0, """    if (flags & 0x84) {
        for (*j = 0; *j < (s32)geometry->numTexCoordSets; (*j)++) {
            n++;
        }
    }
"""),
 "npar": NG0.replace("static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j) {\n    u32 flags = geometry->flags;\n    u32 n = 1;\n",
                     "static inline u32 SkinNumGeometryArrays(R2Geometry *geometry, s32 *j, u32 n) {\n    u32 flags = geometry->flags;\n\n    n = 1;\n"),
}
NGS["npar_direct"] = NGS["npar"].replace(LOOP0, """    if (flags & 0x84) {
        for (*j = 0; *j < geometry->numTexCoordSets; (*j)++) {
            n++;
        }
    }
""")
C1 = "SkinNumGeometryArrays(geometry, &j)].data"
C2 = "        n = SkinNumGeometryArrays(geometry, &j);\n"
REPL = {}
for k, v in NGS.items():
    r = [(NG0, v)]
    if k.startswith("npar"):
        r += [(C1, "SkinNumGeometryArrays(geometry, &j, 0)].data"), (C2, "        n = SkinNumGeometryArrays(geometry, &j, 0);\n")]
    REPL[k] = r

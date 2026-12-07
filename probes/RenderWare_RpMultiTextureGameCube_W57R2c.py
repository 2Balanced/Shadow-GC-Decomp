"""Wave 57 (R2): fn_804A6F8C - the format block as an expanded inline (stack order of its tables)."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("    if (format != NULL) {\n        u8 types[5]")
b = src.index("    /* The GQRs are special", a)
BLOCK = src[a:b]
INL = '''static inline void GcnQuant(GcnStripTriangle *tri, RwGameCubeVertexFormat *format, u32 *q) {
%s}

''' % (BLOCK.replace("tri.", "tri->").replace("gqrPos", "q[0]").replace("gqrNbt", "q[1]").replace("gqrUv", "q[2]"))
FN = "void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {\n"
REPL = {
    "inl": [(FN, INL + FN), (BLOCK, "    GcnQuant(&tri, format, q);\n    gqrPos = q[0];\n    gqrNbt = q[1];\n    gqrUv = q[2];\n"),
            ("    register u32 gqrUv;\n", "    register u32 gqrUv;\n    u32 q[3];\n")],
}
TOPA = "/* Attaches plugin 0x129"
REPL["inl_top"] = [(TOPA, INL.replace("GcnStripTriangle *tri", "struct GcnStripTriangle *tri") + TOPA)] + REPL["inl"][1:]
TOPB = "/* The binormal and tangent of one triangle (hand-written"
REPL["inl_top"] = [(TOPB, INL + TOPB)] + REPL["inl"][1:]
TOPC = "/* Triangle `i` of a list of 8-bit"
REPL["inl_mid"] = [(TOPC, INL + TOPC)] + REPL["inl"][1:]

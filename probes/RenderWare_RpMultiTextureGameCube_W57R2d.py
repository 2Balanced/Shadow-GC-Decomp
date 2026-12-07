"""Wave 57 (R2): fn_804A6F8C - the format block and the GQR setup as one expanded inline."""
SCORE = ["fn_804A6F8C"]
src = open("src/RenderWare/RpMultiTextureGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
a = src.index("    if (format != NULL) {\n        u8 types[5]")
b = src.index("    data = (u8 *)list->data;\n", a)
BLOCK = src[a:b]
DECL = "    register u32 gqr;\n    register u32 gqrPos;\n    register u32 gqrNbt;\n    register u32 gqrUv;\n"
DECLI = "    register u32 Gqr;\n    register u32 gqrPos;\n    register u32 gqrNbt;\n    register u32 gqrUv;\n"
FN = "void fn_804A6F8C(RwGameCubeInstance *instance, RwGameCubeDisplayList *list,\n                 RwGameCubeVertexFormat *format) {\n"
def inl(body, decl=DECLI, sig="GcnStripTriangle *tri, RwGameCubeVertexFormat *format, volatile u32 *saved"):
    body = body.replace("tri.", "tri->").replace("savedGqr5 = gqr", "*saved = Gqr").replace("mfspr gqr", "mfspr Gqr")
    return "static inline void GcnQuant(%s) {\n%s\n%s}\n\n" % (sig, decl, body)
REPL = {
    "asm_inl": [(DECL, "    register u32 gqr;\n"), (FN, inl(BLOCK) + FN), (BLOCK, "    GcnQuant(&tri, format, &savedGqr5);\n")],
}

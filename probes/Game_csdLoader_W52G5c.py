"""Wave 52 (agent G5): LoadFile's file id read after the parameter copies (a memory edge to the stmw)."""
SCORE = ["LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl"]
A = "    u32 texturesLen;\n    if (*(const u32 *)data == 'CPAF') {\n"
REPL = {
 "base": [],
 "cast": [(A, "    u32 texturesLen;\n    if (*(u32 *)data == 'CPAF') {\n")],
 "local": [(A, "    u32 texturesLen;\n    const u32 *words = (const u32 *)data;\n    if (*words == 'CPAF') {\n")],
 "localnc": [(A, "    u32 texturesLen;\n    u32 *words = (u32 *)data;\n    if (*words == 'CPAF') {\n")],
 "localfirst": [(A, "    const u32 *words = (const u32 *)data;\n    u32 texturesLen;\n    if (*words == 'CPAF') {\n")],
 "id": [(A, "    u32 texturesLen;\n    u32 id = *(const u32 *)data;\n    if (id == 'CPAF') {\n"), ("    } else if (*(const u32 *)data == 'FAPC') {", "    } else if (id == 'FAPC') {")],
}
SCORE = [("LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPCvUl", "LoadFile__Q24Chao3CSDFPPvPUlPPvPUlPvUl")]
P = "void LoadFile(void **project, u32 *projectSize, void **textures, u32 *texturesSize, const void *data, u32 size) {"
REPL = {"nc": [(P, P.replace("const void *data", "void *data"))]}
B = "        u32 n = ((const u32 *)data)[1];\n        const u8 *p = (const u8 *)data + 8;\n        SwapEndian(&n, 4);\n"
NC = REPL["nc"]
REPL["pfirst"] = NC + [(B, "        const u8 *p = (const u8 *)data + 8;\n        u32 n = ((const u32 *)data)[1];\n        SwapEndian(&n, 4);\n")]
REPL["split"] = NC + [(B, "        u32 n;\n        const u8 *p;\n        n = ((const u32 *)data)[1];\n        p = (const u8 *)data + 8;\n        SwapEndian(&n, 4);\n")]
REPL["pnc"] = NC + [(B, "        u32 n = ((u32 *)data)[1];\n        u8 *p = (u8 *)data + 8;\n        SwapEndian(&n, 4);\n")]
REPL["pfromn"] = NC + [(B, "        const u32 *w = (const u32 *)data + 1;\n        u32 n = *w;\n        const u8 *p = (const u8 *)(w + 1);\n        SwapEndian(&n, 4);\n")]
REPL["pinc"] = NC + [(B, "        const u8 *p = (const u8 *)data;\n        u32 n = ((const u32 *)p)[1];\n        p += 8;\n        SwapEndian(&n, 4);\n")]

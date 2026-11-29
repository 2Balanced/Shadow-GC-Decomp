"""RenderWare/RpGameCubeVertex.c round 2: fn_80465ED4 (copies the vertices a weld keeps); retail keeps
the header size in r31 and the result in r30."""
SYMBOLS = {"fn_80465ED4": "u32 *fn_80465ED4(u32 *descriptors, u8 *inputs, u32 streams, u32 vertices) {"}
BODY = """
    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;
    u32 *result;
    u32 bytes = headerBytes;
    { u32 i; for (i = 0; i < streams; i++) {
        bytes += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
    }}
    result = rwAlloc(bytes);
    if (result == NULL) return NULL;
    memset(result, 0, headerBytes);
    { u32 i, offset; for (i = 0, offset = headerBytes; i < streams; i++) {
        result[i * 2] = (u32)result + offset;
        offset += descriptors[i * 2 + 1] * rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
    }}
    { u32 i; for (i = 0; i < streams; i++) {
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        { u32 j; for (j = 0; j < vertices; j++) {
            if (((s32 *)descriptors[i * 2])[j] == -1) {
                memcpy(dest, source, size);
                dest += size;
            }
            source += size;
        }}
        result[i * 2 + 1] = descriptors[i * 2 + 1];
    }}
    return result;
"""
BODIES = {"fn_80465ED4": {
    "hb_first": BODY,
    "hb_first_res": BODY.replace("    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n    u32 *result;\n", "    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n    u32 *result;\n"),
    "hb_plain": BODY.replace("(streams & 0x1FFFFFFF) * 8", "streams * 8"),
}}
BODIES["fn_80465ED4"]["rwmalloc"] = BODY.replace("    result = rwAlloc(bytes);\n", "    result = (u32 *)RwMalloc(bytes, 0x3050D);\n")
BODIES["fn_80465ED4"]["rwmalloc_res_first"] = BODY.replace("    result = rwAlloc(bytes);\n", "    result = (u32 *)RwMalloc(bytes, 0x3050D);\n").replace(
    "    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n    u32 *result;\n", "    u32 *result;\n    u32 headerBytes = (streams & 0x1FFFFFFF) * 8;\n")
RB = BODY.replace("    result = rwAlloc(bytes);\n", "    result = (u32 *)RwMalloc(bytes, 0x3050D);\n")
L3 = """        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        { u32 j; for (j = 0; j < vertices; j++) {
"""
BODIES["fn_80465ED4"]["m_j_top"] = RB.replace(L3, """        u32 j;
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        { for (j = 0; j < vertices; j++) {
""")
BODIES["fn_80465ED4"]["m_ds_first"] = RB.replace(L3, """        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        { u32 j; for (j = 0; j < vertices; j++) {
""")
BODIES["fn_80465ED4"]["m_sd"] = RB.replace(L3, """        u32 size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        u8 *source = *(u8 **)(inputs + i * 0x18);
        u8 *dest = (u8 *)result[i * 2];
        { u32 j; for (j = 0; j < vertices; j++) {
""")
BODIES["fn_80465ED4"]["m_decl_assign"] = RB.replace(L3, """        u32 size;
        u8 *dest;
        u8 *source;
        u32 j;
        size = rwElementSize(*(u32 *)(inputs + i * 0x18 + 4));
        source = *(u8 **)(inputs + i * 0x18);
        dest = (u8 *)result[i * 2];
        { for (j = 0; j < vertices; j++) {
""")
SW = """        u32 size;
        u8 *dest = (u8 *)result[i * 2];
        u8 *source = *(u8 **)(inputs + i * 0x18);
        switch (*(u32 *)(inputs + i * 0x18 + 4)) {
        case 1: size = 1; break;
        case 2: size = 2; break;
        case 3: size = 3; break;
        case 4: size = 4; break;
        case 6: size = 4; break;
        case 7: size = 8; break;
        case 8: size = 12; break;
        case 9: size = 16; break;
        case 10: size = 4; break;
        default: size = 0; break;
        }
        { u32 j; for (j = 0; j < vertices; j++) {
"""
BODIES["fn_80465ED4"]["m_switch"] = RB.replace(L3, SW)
BODIES["fn_80465ED4"]["m_switch_top"] = RB.replace(L3, SW.replace("        u32 size;\n        u8 *dest = (u8 *)result[i * 2];\n        u8 *source = *(u8 **)(inputs + i * 0x18);\n",
    "        u32 size;\n        u8 *dest;\n        u8 *source;\n").replace("        { u32 j; for (j = 0; j < vertices; j++) {\n",
    "        dest = (u8 *)result[i * 2];\n        source = *(u8 **)(inputs + i * 0x18);\n        { u32 j; for (j = 0; j < vertices; j++) {\n"))

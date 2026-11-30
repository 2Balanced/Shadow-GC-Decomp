"""Wave 44, RenderWare/RpWorldStream: fn_804556F4 with common-subexpression elimination off (the
world's list head is computed again after the sector calls, as retail does): the vertex count as
a local, the zero shared by the object header and the set-up call, and where the last loop's
offset is zeroed."""
SCORE = ["fn_804556F4"]
SZ = """    if ((flags & 0x01000000) == 0) {
        size += header[5] * 12;
        if ((flags & 0x10) != 0) {
            size += header[5] * 4;
        }
        if ((flags & 0x08) != 0) {
            size += header[5] * 4;
        }
        if (stride != 0) {
            size += stride * header[5] * 8;
        }
        size += header[4] * 8;
    }
"""
SZV = SZ.replace("        size += header[5] * 12;", "        u32 numVertices = header[5];\n\n        size += numVertices * 12;").replace("header[5]", "numVertices")
SZV2 = SZ.replace("        size += header[5] * 12;", "        s32 numVertices = (s32)header[5];\n\n        size += numVertices * 12;").replace("header[5]", "numVertices")
OBJ = """    ((u8 *)object)[0] = 7;
    ((u8 *)object)[1] = 0;
    ((u8 *)object)[2] = 0;
    ((u8 *)object)[3] = 0;
    object[1] = 0;
    ((u8 *)object)[3] = 1;
    fn_8045FCFC(object, size, 0);
"""
OFF = "    { u32 offset = 0;\n    { s32 i; for (i = 0; i < (s32)object[5]; i++) {"
REPL = {
    "cur": [],
    "nv": [(SZ, SZV)],
    "nv_s": [(SZ, SZV2)],
}
for k, o in {
    "zero_var": OBJ.replace("    ((u8 *)object)[0] = 7;", "    { u32 zero = 0;\n    ((u8 *)object)[0] = 7;").replace("= 0;", "= zero;").replace("size, 0);", "size, zero);\n    }"),
    "chain": "    ((u8 *)object)[0] = 7;\n    ((u8 *)object)[1] = ((u8 *)object)[2] = ((u8 *)object)[3] = 0;\n    object[1] = 0;\n    ((u8 *)object)[3] = 1;\n    fn_8045FCFC(object, size, 0);\n",
    "null": OBJ.replace("    object[1] = 0;", "    object[1] = (u32)NULL;").replace("size, 0);", "size, NULL);"),
}.items():
    REPL["nv_" + k] = [(SZ, SZV), (OBJ, o)]
REPL["nv_off_i0"] = [(SZ, SZV), (OFF, "    { u32 offset;\n    { s32 i; for (i = 0, offset = 0; i < (s32)object[5]; i++) {")]
REPL["nv_off_i1"] = [(SZ, SZV), (OFF, "    { u32 offset;\n    { s32 i; for (offset = 0, i = 0; i < (s32)object[5]; i++) {")]
REPL["nv_off_idx"] = [(SZ, SZV), (OFF, "    {\n    { s32 i; for (i = 0; i < (s32)object[5]; i++) {"), ("(u32 *)*(u32 *)(object[4] + offset);", "((u32 **)object[4])[i];"), ("        offset += 4;\n", "")]

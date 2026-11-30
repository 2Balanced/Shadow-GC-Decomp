"""Wave 44, RenderWare/RpWorldStream: fn_80454CE4. Retail keeps the three vertex-array sizes, the
texture-coordinate loop's counter and the triangle size in r24, one below the stride (r25): one
variable serving as size and as counter would be one node that the stride interferes with."""
SCORE = ["fn_80454CE4"]
HO = [("""    u32 *base;
    s32 status = 1;
    u32 version;
    s32 header[11];

    if (fn_8047CF50(stream, 1, NULL, &version) == 0) {""", """    u32 *base;
    u32 stride;
    s32 i;
    s32 header[11];
    u32 version;
    u32 error[2];
    s32 status = 1;

    if (fn_8047CF50(stream, 1, NULL, &version) == 0) {"""),
("""    if (version < 0x00035000 || version > 0x00037002) {
        u32 error[2];
        error[0] = 2;
        error[1] = fn_8047DC28(0x80000004);
        fn_8047DB84(error);
        return NULL;
    }
    if (fn_80480D4C(stream, header, 44) != 44) {""", """    if (version < 0x00035000 || version > 0x00037002) {
        error[0] = 2;
        error[1] = fn_8047DC28(0x80000004);
        fn_8047DB84(error);
        return NULL;
    }
    if (fn_80480D4C(stream, header, 44) != 44) {"""),
("                u32 stride;\n                s32 i;\n\n", "\n")]
LOOP = """                for (i = 0; i < (s32)object[8]; i++) {
                    base[4 + i] = (u32)WorldStreamAlloc(cursor, stride);
                    if (status != 0 && base[4 + i] == 0) {
                        RWCPP17_ERROR13(stride);
                        status = 0;
                        break;
                    }
                    if (status != 0 && fn_8047D784(stream, (void *)base[4 + i], stride) == 0) {
                        status = 0;
                        break;
                    }
                }
"""
LOOP_SIZE = LOOP.replace("(i = 0; i < (s32)object[8]; i++)", "(size = 0; (s32)size < (s32)object[8]; size++)").replace("4 + i", "4 + size")
TRI = "            u32 size = header[1] * 8;\n"
REPL = {
    "cur": [],
    "hoist": HO,
    "one_u32": HO + [("            u32 size;\n\n            size = header[2] * 12;", "            size = header[2] * 12;"), ("    u32 stride;\n    s32 i;\n", "    u32 stride;\n    u32 size;\n"), (LOOP, LOOP_SIZE), (TRI, "            size = header[1] * 8;\n")],
    "one_s32": HO + [("            u32 size;\n\n            size = header[2] * 12;", "            size = header[2] * 12;"), ("    u32 stride;\n    s32 i;\n", "    u32 stride;\n    s32 size;\n"), (LOOP, LOOP_SIZE.replace("(s32)size", "size")), (TRI, "            size = header[1] * 8;\n")],
    "one_u32_tri_own": HO + [("            u32 size;\n\n            size = header[2] * 12;", "            size = header[2] * 12;"), ("    u32 stride;\n    s32 i;\n", "    u32 stride;\n    u32 size;\n"), (LOOP, LOOP_SIZE)],
    "sizes_fn_scope": HO + [("            u32 size;\n\n            size = header[2] * 12;", "            size = header[2] * 12;"), ("    u32 stride;\n    s32 i;\n", "    u32 stride;\n    s32 i;\n    u32 size;\n"), (TRI, "            size = header[1] * 8;\n")],
}
# a size variable of its own in each of the three vertex-array blocks
S2 = "            if (status != 0 && (flags & 0x10) != 0) {\n                size = header[2] * 4;\n"
S3 = "            if (status != 0 && (flags & 0x08) != 0) {\n                size = header[2] * 4;\n"
OWN = [(S2, S2.replace("                size = ", "                u32 size = ")), (S3, S3.replace("                size = ", "                u32 size = "))]
REPL["own23"] = HO + OWN
REPL["own23_nohoist"] = OWN
# the old-format unpacking written in place with the function's own counter: the second loop over
# one counter starts its strength-reduced offset as a copy of the zeroed counter
CALL = "                SectorConvertTriangles(base, header);\n"
def inplace(packed_decl=True, src=True):
    return """                for (i = 0; i < header[1]; i++) {
                    u32 packed[2];
                    u32 *source = (u32 *)base[1] + i * 2;

                    packed[0] = source[0];
                    packed[1] = source[1];
                    ((u16 *)base[1])[i * 4] = ((u16 *)packed)[1];
                    ((u16 *)base[1])[i * 4 + 1] = ((u16 *)packed)[2];
                    ((u16 *)base[1])[i * 4 + 2] = ((u16 *)packed)[3];
                    ((u16 *)base[1])[i * 4 + 3] = ((u16 *)packed)[0];
                }
"""
REPL["own23_inplace"] = HO + OWN + [(CALL, inplace())]
REPL["own23_inplace_j"] = HO + OWN + [(CALL, "                s32 j;\n" + inplace().replace("(i = 0; i < header[1]; i++)", "(j = 0; j < header[1]; j++)").replace("i * ", "j * "))]

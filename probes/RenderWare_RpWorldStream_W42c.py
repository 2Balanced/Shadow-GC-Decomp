"""Wave 42, RenderWare/RpWorldStream: fn_804556F4 (RpWorldStreamRead)."""
SCORE = ["fn_804556F4"]
SRC = open("src/RenderWare/RpWorldStream.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 *fn_804556F4(void *stream) {")
FN = SRC[a:SRC.index("\n } } } }}\n", a) + 11]
R_DECL = ("""    { u32 *object;
    u32 size = lbl_8056D898[0];
    size += header[6] * 24;
    size += header[7] * lbl_8056D880[0];
    { u32 stride;
    u32 flags = header[9];
""", """    { u32 stride;
    u32 *object;
    u32 size = lbl_8056D898[0];
    u32 flags;
    size += header[6] * 24;
    size += header[7] * lbl_8056D880[0];
    { flags = header[9];
""")
R_LIST = ("""    object[11] = (u32)(object + 11);
    object[12] = (u32)(object + 11);
    object[13] = (u32)(object + 13);
    object[14] = (u32)(object + 13);
    object[15] = (u32)(object + 15);
    object[16] = (u32)(object + 15);
""", """    object[12] = object[11] = (u32)(object + 11);
    object[14] = object[13] = (u32)(object + 13);
    object[16] = object[15] = (u32)(object + 15);
""")
R_BOX = ("""    object[20] = header[10];
    object[21] = header[11];
    object[22] = header[12];
    object[23] = header[13];
    object[24] = header[14];
    object[25] = header[15];
""", """    *(WorldBBox *)&object[20] = *(WorldBBox *)&header[10];
""")
BOXT = ("u32 *fn_804556F4(void *stream) {", """/* A bounding box as the world reader copies it: six words. */
typedef struct WorldBBox {
    f32 sup[3];
    f32 inf[3];
} WorldBBox;

u32 *fn_804556F4(void *stream) {""")
REPL = {"base": [], "d": [R_DECL], "dl": [R_DECL, R_LIST], "dlb": [R_DECL, R_LIST, R_BOX, BOXT], "lb": [R_LIST, R_BOX, BOXT]}
OLDBLK = """    { u32 *object;
    u32 size = lbl_8056D898[0];
    size += header[6] * 24;
    size += header[7] * lbl_8056D880[0];
    { u32 stride;
    u32 flags = header[9];
    u32 masked = flags & 0x00FF0000;
"""
def decl(order, extra=""):
    D = {"stride": "    u32 stride;\n", "object": "    u32 *object;\n", "size": "    u32 size;\n",
         "flags": "    u32 flags;\n", "masked": "    u32 masked;\n"}
    return ("    { " + "".join(D[o] for o in order).lstrip() + "    size = lbl_8056D898[0];\n    size += header[6] * 24;\n"
            "    size += header[7] * lbl_8056D880[0];\n    {\n    flags = header[9];\n    masked = flags & 0x00FF0000;\n")
import itertools
REPL = {"lb": [R_LIST, R_BOX, BOXT]}
for order in itertools.permutations(["stride", "object", "size", "flags", "masked"]):
    if order.index("stride") > 1:
        continue
    REPL["p_" + "-".join(order)] = [(OLDBLK, decl(order)), R_LIST, R_BOX, BOXT]
STR_OLD = """    { u32 stride;
    u32 flags = header[9];
    u32 masked = flags & 0x00FF0000;
    if (masked != 0) {
        stride = ((s32)masked) >> 16;
    } else if ((flags & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (flags >> 2) & 1;
    }
"""
NTC = """/* The number of texture coordinate sets a geometry format word asks for. */
static inline u32 WorldNumTexCoordSets(u32 flags) {
    u32 masked = flags & 0x00FF0000;

    if (masked != 0) {
        return ((s32)masked) >> 16;
    }
    if ((flags & 0x80) != 0) {
        return 2;
    }
    return (flags >> 2) & 1;
}

"""
NTC2 = NTC.replace("WorldNumTexCoordSets", "WorldNumTexCoordSets2").replace("""    u32 masked = flags & 0x00FF0000;

    if (masked != 0) {
        return ((s32)masked) >> 16;
    }
    if ((flags & 0x80) != 0) {
        return 2;
    }
    return (flags >> 2) & 1;""", """    return (flags & 0x00FF0000) ? ((s32)(flags & 0x00FF0000)) >> 16 : ((flags & 0x80) ? 2 : ((flags >> 2) & 1));""")
REPL = {
  "n1": [(STR_OLD, """    { u32 stride;
    u32 flags = header[9];
    stride = WorldNumTexCoordSets(flags);
"""), ("u32 *fn_804556F4(void *stream) {", NTC + "u32 *fn_804556F4(void *stream) {"), R_LIST, R_BOX, BOXT],
  "n2": [(STR_OLD, """    { u32 stride;
    u32 flags = header[9];
    stride = WorldNumTexCoordSets2(flags);
"""), ("u32 *fn_804556F4(void *stream) {", NTC2 + "u32 *fn_804556F4(void *stream) {"), R_LIST, R_BOX, BOXT],
  "n3": [(STR_OLD, """    { u32 flags = header[9];
    u32 stride = WorldNumTexCoordSets(flags);
"""), ("u32 *fn_804556F4(void *stream) {", NTC + "u32 *fn_804556F4(void *stream) {"), R_LIST, R_BOX, BOXT],
}
OLD2 = OLDBLK.replace("""    u32 masked = flags & 0x00FF0000;
""", "") 
STR2 = """    if (masked != 0) {
        stride = ((s32)masked) >> 16;
    } else if ((flags & 0x80) != 0) {
        stride = 2;
    } else {
        stride = (flags >> 2) & 1;
    }
"""
def decl2(order):
    D = {"stride": "    u32 stride;\n", "object": "    u32 *object;\n", "size": "    u32 size;\n", "flags": "    u32 flags;\n"}
    return ("    { " + "".join(D[o] for o in order).lstrip() + "    size = lbl_8056D898[0];\n    size += header[6] * 24;\n"
            "    size += header[7] * lbl_8056D880[0];\n    {\n    flags = header[9];\n    stride = WorldNumTexCoordSets(flags);\n")
REPL = {}
for order in itertools.permutations(["stride", "object", "size", "flags"]):
    REPL["q_" + "-".join(order)] = [(OLDBLK + STR2, decl2(order)), ("u32 *fn_804556F4(void *stream) {", NTC + "u32 *fn_804556F4(void *stream) {"), R_LIST, R_BOX, BOXT]
REPL = {"lb": [R_LIST, R_BOX, BOXT]}

"""Wave 42, RenderWare/RpWorldStream: fn_80454CE4 (world sector reader) rewritten from retail."""
SCORE = ["fn_80454CE4"]
SRC = open("src/RenderWare/RpWorldStream.c", newline="").read().replace("\r\n", "\n")
a = SRC.index("u32 *fn_80454CE4(void *stream, u8 **cursor, u32 *object, u32 flags) {")
FN = SRC[a:SRC.index("\n } } }}\n", a) + 9]
HELPER = """static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {
    void *memory = *cursor;
    *cursor += size;
    return memory;
}

"""
CONV_INLINE = """/* Pre-3.6.0.2 streams pack each triangle as two words; this unpacks them to four halfwords. */
static inline void SectorConvertTriangles(u32 *sector, s32 numTriangles) {
    s32 i;

    for (i = 0; i < numTriangles; i++) {
        u32 packed[2];

        packed[0] = ((u32 *)sector[1])[i * 2];
        packed[1] = ((u32 *)sector[1])[i * 2 + 1];
        ((u16 *)sector[1])[i * 4] = ((u16 *)packed)[1];
        ((u16 *)sector[1])[i * 4 + 1] = ((u16 *)packed)[2];
        ((u16 *)sector[1])[i * 4 + 2] = ((u16 *)packed)[3];
        ((u16 *)sector[1])[i * 4 + 3] = ((u16 *)packed)[0];
    }
}

"""
BODY = """u32 *fn_80454CE4(void *stream, u8 **cursor, u32 *object, u32 flags) {
    u32 *base;
    s32 status = 1;
    u32 version;
    s32 header[11];

    if (fn_8047CF50(stream, 1, NULL, &version) == 0) {
        return NULL;
    }
    if (version < 0x00035000 || version > 0x00037002) {
        u32 error[2];
        error[0] = 2;
        error[1] = fn_8047DC28(0x80000004);
        fn_8047DB84(error);
        return NULL;
    }
    if (fn_80480D4C(stream, header, 44) != 44) {
        return NULL;
    }
    fn_8047D254(header, 44);
    base = (u32 *)WorldStreamAlloc(cursor, lbl_8056D880[0]);
    if (base == NULL) {
        RWCPP17_ERROR13(lbl_8056D880[0]);
        return NULL;
    }
    base[0] = 0xFFFFFFFF;
    base[27] = header[3];
    base[28] = header[4];
    base[29] = header[5];
    base[24] = header[6];
    base[25] = header[7];
    base[26] = header[8];
    ((u16 *)base)[64] = (u16)header[0];
    ((u16 *)base)[66] = (u16)header[1];
    ((u16 *)base)[65] = (u16)header[2];
    base[1] = 0;
    base[2] = 0;
    base[12] = 0;
    base[3] = 0;
    memset(base + 4, 0, 32);
    base[31] = 0;
    base[13] = 0;
    base[30] = 0;
    base[14] = (u32)(base + 14);
    base[15] = (u32)(base + 14);
    base[16] = (u32)(base + 16);
    base[17] = (u32)(base + 16);
    if ((object[2] & 0x01000000) == 0) {
        if (header[2] != 0) {
            u32 size = header[2] * 12;
            base[2] = (u32)WorldStreamAlloc(cursor, size);
            if (base[2] == 0) {
                RWCPP17_ERROR13(size);
                status = 0;
            }
            if (status != 0 && fn_8047D784(stream, (void *)base[2], size) == 0) {
                status = 0;
            }
            if (status != 0 && (flags & 0x10) != 0) {
                size = header[2] * 4;
                base[3] = (u32)WorldStreamAlloc(cursor, size);
                if (base[3] == 0) {
                    RWCPP17_ERROR13(size);
                    status = 0;
                }
                if (status != 0 && fn_80480D4C(stream, (void *)base[3], size) != size) {
                    status = 0;
                }
            }
            if (status != 0 && (flags & 0x08) != 0) {
                size = header[2] * 4;
                base[12] = (u32)WorldStreamAlloc(cursor, size);
                if (base[12] == 0) {
                    RWCPP17_ERROR13(size);
                    status = 0;
                }
                if (status != 0 && fn_80480D4C(stream, (void *)base[12], size) == 0) {
                    status = 0;
                }
            }
            if (status != 0 && (s32)object[8] > 0) {
                u32 *texCoords = base;
                s32 i;
                u32 stride = ((u16 *)base)[65] * 8;

                for (i = 0; i < (s32)object[8]; i++) {
                    texCoords[4] = (u32)WorldStreamAlloc(cursor, stride);
                    if (status != 0 && texCoords[4] == 0) {
                        RWCPP17_ERROR13(stride);
                        status = 0;
                        break;
                    }
                    if (status != 0 && fn_8047D784(stream, (void *)texCoords[4], stride) == 0) {
                        status = 0;
                        break;
                    }
                    texCoords++;
                }
            }
        }
        if (status != 0 && header[1] != 0) {
            u32 size = header[1] * 8;
            base[1] = (u32)WorldStreamAlloc(cursor, size);
            if (base[1] == 0) {
                RWCPP17_ERROR13(size);
                status = 0;
            }
            if (status != 0 && fn_8047D684(stream, (void *)base[1], size) == 0) {
                status = 0;
            }
            if (status != 0 && version < 0x00036002) {
                SectorConvertTriangles(base, header[1]);
            }
        }
    }
    if (status != 0) {
        fn_8048209C(lbl_8056D880, base);
        sectorExtA = 0;
        sectorExtB = 0;
        if (status != 0 && fn_804816AC(lbl_8056D880, stream, base) == 0) {
            status = 0;
        }
        if (status != 0 && sectorExtA != 0) {
            fn_80481870(lbl_8056D880, sectorExtA, base, sectorExtB);
        }
    }
    if (status == 0) {
        if ((((u8 *)object)[3] & 1) != 0) {
            fn_8045F6E0(base);
        } else {
            fn_8045F7D0(base);
        }
        return NULL;
    }
    return base;
}
"""
REPL = {"v1": [(FN, HELPER + CONV_INLINE + BODY), ("static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {\n    void *memory = *cursor;\n    *cursor += size;\n    return memory;\n}\n\nu32 *fn_804552AC", "u32 *fn_804552AC")]}
CONV2 = """/* Pre-3.6.0.2 streams pack each triangle as two words; this unpacks them to four halfwords. */
static inline void SectorConvertTriangles(u32 *sector, const s32 *header) {
    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];

        packed[0] = ((u32 *)sector[1])[i * 2];
        packed[1] = ((u32 *)sector[1])[i * 2 + 1];
        ((u16 *)sector[1])[i * 4] = ((u16 *)packed)[1];
        ((u16 *)sector[1])[i * 4 + 1] = ((u16 *)packed)[2];
        ((u16 *)sector[1])[i * 4 + 2] = ((u16 *)packed)[3];
        ((u16 *)sector[1])[i * 4 + 3] = ((u16 *)packed)[0];
    }
}

"""
B2 = BODY.replace("                SectorConvertTriangles(base, header[1]);", "                SectorConvertTriangles(base, header);")
B3 = B2.replace("""        if (header[2] != 0) {
            u32 size = header[2] * 12;
            base[2]""", """        if (header[2] != 0) {
            u32 size;

            size = header[2] * 12;
            base[2]""").replace("""                u32 *texCoords = base;
                s32 i;
                u32 stride = ((u16 *)base)[65] * 8;
""", """                u32 *texCoords = base;
                u32 stride;
                s32 i;

                stride = ((u16 *)base)[65] * 8;
""")
REPL = {"v2": [(FN, HELPER + CONV2 + B2), ("static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {\n    void *memory = *cursor;\n    *cursor += size;\n    return memory;\n}\n\nu32 *fn_804552AC", "u32 *fn_804552AC")],
        "v3": [(FN, HELPER + CONV2 + B3), ("static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {\n    void *memory = *cursor;\n    *cursor += size;\n    return memory;\n}\n\nu32 *fn_804552AC", "u32 *fn_804552AC")]}
TAILFIX = ("static inline void *WorldStreamAlloc(u8 **cursor, u32 size) {\n    void *memory = *cursor;\n    *cursor += size;\n    return memory;\n}\n\nu32 *fn_804552AC", "u32 *fn_804552AC")
CONV3 = CONV2.replace("""        packed[0] = ((u32 *)sector[1])[i * 2];
        packed[1] = ((u32 *)sector[1])[i * 2 + 1];""", """        u32 *source = (u32 *)sector[1] + i * 2;

        packed[0] = source[0];
        packed[1] = source[1];""").replace("""        u32 packed[2];
""", """        u32 packed[2];
""")
CONV4 = CONV3.replace("""        u32 *source = (u32 *)sector[1] + i * 2;

        packed[0] = source[0];
        packed[1] = source[1];""", """        packed[0] = ((u32 *)(sector[1] + i * 8))[0];
        packed[1] = ((u32 *)(sector[1] + i * 8))[1];""")
T_OLD = """                u32 *texCoords = base;
                u32 stride;
                s32 i;

                stride = ((u16 *)base)[65] * 8;

                for (i = 0; i < (s32)object[8]; i++) {
                    texCoords[4] = (u32)WorldStreamAlloc(cursor, stride);
                    if (status != 0 && texCoords[4] == 0) {
                        RWCPP17_ERROR13(stride);
                        status = 0;
                        break;
                    }
                    if (status != 0 && fn_8047D784(stream, (void *)texCoords[4], stride) == 0) {
                        status = 0;
                        break;
                    }
                    texCoords++;
                }"""
T1 = """                u32 stride;
                s32 i;

                stride = ((u16 *)base)[65] * 8;

                for (i = 0; i < (s32)object[8]; i++) {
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
                }"""
T2 = T1.replace("""                u32 stride;
                s32 i;
""", """                s32 i;
                u32 stride;
""")
REPL = {}
for cn, cv in (("c2", CONV2), ("c3", CONV3), ("c4", CONV4)):
    for tn, tv in (("t0", T_OLD), ("t1", T1), ("t2", T2)):
        REPL[cn + tn] = [(FN, HELPER + cv + B3.replace(T_OLD, tv)), TAILFIX]
BEST = B3.replace(T_OLD, T1)
ALLOC_OLD = "    base = (u32 *)WorldStreamAlloc(cursor, lbl_8056D880[0]);\n"
ALLOCS = {
    "aH": ALLOC_OLD,
    "aD": "    base = (u32 *)*cursor;\n    *cursor += lbl_8056D880[0];\n",
    "aS": "    {\n        u32 size = lbl_8056D880[0];\n\n        base = (u32 *)WorldStreamAlloc(cursor, size);\n    }\n",
}
CONVS = {"c3": CONV3,
         "c5": CONV3.replace("""    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];
        u32 *source = (u32 *)sector[1] + i * 2;
""", """    u32 *source;
    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];

        source = (u32 *)sector[1] + i * 2;
"""),
         "c6": CONV3.replace("""    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];
        u32 *source = (u32 *)sector[1] + i * 2;
""", """    s32 i;
    u32 *source;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];

        source = (u32 *)sector[1] + i * 2;
"""),
         "c7": CONV3.replace("""    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 packed[2];
        u32 *source = (u32 *)sector[1] + i * 2;
""", """    u32 packed[2];
    s32 i;

    for (i = 0; i < header[1]; i++) {
        u32 *source = (u32 *)sector[1] + i * 2;
""").replace("        u32 packed[2];\n\n", "")}
SZ_OLD = """        if (header[2] != 0) {
            u32 size;

            size = header[2] * 12;"""
SIZES = {"s0": None,
         "s1": [(SZ_OLD, """        if (header[2] != 0) {
            size = header[2] * 12;"""), ("    s32 header[11];\n", "    s32 header[11];\n    u32 size;\n"),
                ("""        if (status != 0 && header[1] != 0) {
            u32 size = header[1] * 8;""", """        if (status != 0 && header[1] != 0) {
            size = header[1] * 8;""")],
         "s2": [(SZ_OLD, """        if (header[2] != 0) {
            size = header[2] * 12;"""), ("    u32 *base;\n", "    u32 size;\n    u32 *base;\n"),
                ("""        if (status != 0 && header[1] != 0) {
            u32 size = header[1] * 8;""", """        if (status != 0 && header[1] != 0) {
            size = header[1] * 8;""")],
         "s3": [(SZ_OLD, """        if (header[2] != 0) {
            size = header[2] * 12;"""), ("    if ((object[2] & 0x01000000) == 0) {\n", "    if ((object[2] & 0x01000000) == 0) {\n        u32 size;\n\n"),
                ("""        if (status != 0 && header[1] != 0) {
            u32 size = header[1] * 8;""", """        if (status != 0 && header[1] != 0) {
            size = header[1] * 8;""")],
}
REPL = {}
for an, av in ALLOCS.items():
    for cn, cv in CONVS.items():
        for sn, sv in SIZES.items():
            body = BEST.replace(ALLOC_OLD, av)
            if sv:
                for o, n in sv:
                    assert o in body, (sn, o[:40])
                    body = body.replace(o, n)
            REPL["%s_%s_%s" % (an, cn, sn)] = [(FN, HELPER + cv + body), TAILFIX]
BASEV = BEST
L_OLD = """    base[31] = 0;
    base[13] = 0;
    base[30] = 0;
    base[14] = (u32)(base + 14);
    base[15] = (u32)(base + 14);
    base[16] = (u32)(base + 16);
    base[17] = (u32)(base + 16);
"""
LS = {
    "l0": L_OLD,
    "l1": """    base[14] = (u32)(base + 14);
    base[15] = (u32)(base + 14);
    base[16] = (u32)(base + 16);
    base[17] = (u32)(base + 16);
    base[31] = 0;
    base[13] = 0;
    base[30] = 0;
""",
    "l2": """    base[31] = 0;
    base[13] = 0;
    base[30] = 0;
    base[15] = base[14] = (u32)(base + 14);
    base[17] = base[16] = (u32)(base + 16);
""",
    "l3": """    base[31] = 0;
    base[13] = 0;
    base[30] = 0;
    base[14] = base[15] = (u32)(base + 14);
    base[16] = base[17] = (u32)(base + 16);
""",
    "l4": """    base[31] = base[13] = base[30] = 0;
    base[14] = (u32)(base + 14);
    base[15] = (u32)(base + 14);
    base[16] = (u32)(base + 16);
    base[17] = (u32)(base + 16);
""",
    "l5": """    base[30] = base[13] = base[31] = 0;
    base[14] = (u32)(base + 14);
    base[15] = (u32)(base + 14);
    base[16] = (u32)(base + 16);
    base[17] = (u32)(base + 16);
""",
}
REPL = {}
for ln, lv in LS.items():
    REPL[ln] = [(FN, HELPER + CONV3 + BASEV.replace(L_OLD, lv)), TAILFIX]
BASEV2 = BASEV.replace(L_OLD, LS["l2"])
PRE_OLD = """    base[0] = 0xFFFFFFFF;
    base[27] = header[3];
    base[28] = header[4];
    base[29] = header[5];
    base[24] = header[6];
    base[25] = header[7];
    base[26] = header[8];
    ((u16 *)base)[64] = (u16)header[0];
    ((u16 *)base)[66] = (u16)header[1];
    ((u16 *)base)[65] = (u16)header[2];
    base[1] = 0;
    base[2] = 0;
    base[12] = 0;
    base[3] = 0;
"""
INIT1 = """static inline void SectorInitialize(u32 *sector, const s32 *header) {
    sector[0] = 0xFFFFFFFF;
    sector[27] = header[3];
    sector[28] = header[4];
    sector[29] = header[5];
    sector[24] = header[6];
    sector[25] = header[7];
    sector[26] = header[8];
    ((u16 *)sector)[64] = (u16)header[0];
    ((u16 *)sector)[66] = (u16)header[1];
    ((u16 *)sector)[65] = (u16)header[2];
    sector[1] = 0;
    sector[2] = 0;
    sector[12] = 0;
    sector[3] = 0;
}

"""
INIT2 = INIT1.replace("    sector[3] = 0;\n}", """    sector[3] = 0;
    memset(sector + 4, 0, 32);
    sector[31] = 0;
    sector[13] = 0;
    sector[30] = 0;
    sector[15] = sector[14] = (u32)(sector + 14);
    sector[17] = sector[16] = (u32)(sector + 16);
}""")
MS = """    memset(base + 4, 0, 32);
""" + LS["l2"]
REPL = {"i1": [(FN, HELPER + CONV3 + INIT1 + BASEV2.replace(PRE_OLD, "    SectorInitialize(base, header);\n")), TAILFIX],
        "i2": [(FN, HELPER + CONV3 + INIT2 + BASEV2.replace(PRE_OLD + MS, "    SectorInitialize(base, header);\n")), TAILFIX]}
EXP = BASEV2
REPL = {
  "e_nohdr": [(FN, HELPER + CONV3 + EXP.replace(PRE_OLD, "    base[0] = 0xFFFFFFFF;\n    base[1] = 0;\n")), TAILFIX],
  "e_nomemset": [(FN, HELPER + CONV3 + EXP.replace("    memset(base + 4, 0, 32);\n", "")), TAILFIX],
  "e_notail": [(FN, HELPER + CONV3 + EXP[:EXP.index("    if ((object[2] & 0x01000000) == 0) {")] + "    return base;\n}\n"), TAILFIX],
}
CP_OLD = """    base[27] = header[3];
    base[28] = header[4];
    base[29] = header[5];
    base[24] = header[6];
    base[25] = header[7];
    base[26] = header[8];
"""
CP1 = """    *(R2V3d *)&base[27] = *(R2V3d *)&header[3];
    *(R2V3d *)&base[24] = *(R2V3d *)&header[6];
"""
V3D = """typedef struct R2V3d {
    f32 x;
    f32 y;
    f32 z;
} R2V3d;

"""
REPL = {"cp1": [(FN, V3D + HELPER + CONV3 + BASEV2.replace(CP_OLD, CP1)), TAILFIX]}
CPV = BASEV2.replace(CP_OLD, CP1)
SH = """    ((u16 *)base)[64] = (u16)header[0];
    ((u16 *)base)[66] = (u16)header[1];
    ((u16 *)base)[65] = (u16)header[2];
"""
ZS = """    base[1] = 0;
    base[2] = 0;
    base[12] = 0;
    base[3] = 0;
"""
REPL = {"x_nocp": [(FN, V3D + HELPER + CONV3 + CPV.replace(CP1, "")), TAILFIX],
        "x_nosh": [(FN, V3D + HELPER + CONV3 + CPV.replace(SH, "")), TAILFIX],
        "x_nozs": [(FN, V3D + HELPER + CONV3 + CPV.replace(ZS, "")), TAILFIX],
        "x_nom1": [(FN, V3D + HELPER + CONV3 + CPV.replace("    base[0] = 0xFFFFFFFF;\n", "")), TAILFIX]}
SEC = """/* The world sector's halfword counts (RpWorldSector, 0x80-0x85). */
typedef struct SectorCounts {
    u8 pad[0x80];
    u16 matListWindowBase;
    u16 numVertices;
    u16 numTriangles;
} SectorCounts;

"""
SH1 = """    ((SectorCounts *)base)->matListWindowBase = (u16)header[0];
    ((SectorCounts *)base)->numTriangles = (u16)header[1];
    ((SectorCounts *)base)->numVertices = (u16)header[2];
"""
CPV2 = CPV.replace(SH, SH1).replace("                stride = ((u16 *)base)[65] * 8;", "                stride = ((SectorCounts *)base)->numVertices * 8;")
REPL = {"y1": [(FN, V3D + SEC + HELPER + CONV3 + CPV2), TAILFIX]}
SH2 = """    ((SectorCounts *)base)->matListWindowBase = header[0];
    ((SectorCounts *)base)->numTriangles = header[1];
    ((SectorCounts *)base)->numVertices = header[2];
"""
HDRS = """/* The world sector's chunk header. */
typedef struct SectorHeader {
    s32 matListWindowBase;
    s32 numTriangles;
    s32 numVertices;
    R2V3d sup;
    R2V3d inf;
    s32 unused9;
    s32 unused10;
} SectorHeader;

"""
REPL = {"y2": [(FN, V3D + SEC + HELPER + CONV3 + CPV2.replace(SH1, SH2)), TAILFIX],
        "y3": [(FN, V3D + SEC + HELPER + CONV3 + CPV2.replace(SH1, "").replace(ZS, ZS + SH1)), TAILFIX],
        "y4": [(FN, V3D + SEC + HELPER + CONV3 + CPV2.replace(SH1, "").replace(CP1, SH1 + CP1)), TAILFIX]}
import re as _re
def structify(body):
    names = {0: "matListWindowBase", 1: "numTriangles", 2: "numVertices", 9: "unused9", 10: "unused10"}
    b = body.replace("    s32 header[11];\n", "    SectorHeader header;\n")
    b = b.replace("fn_80480D4C(stream, header, 44)", "fn_80480D4C(stream, &header, 44)").replace("fn_8047D254(header, 44)", "fn_8047D254(&header, 44)")
    b = b.replace("*(R2V3d *)&header[3]", "header.sup").replace("*(R2V3d *)&header[6]", "header.inf")
    b = b.replace("SectorConvertTriangles(base, header);", "SectorConvertTriangles(base, &header.numTriangles - 1);")
    b = _re.sub(r"header\[(\d+)\]", lambda m: "header." + names[int(m.group(1))], b)
    return b
YB = structify(CPV2.replace(SH1, SH2))
REPL = {"z1": [(FN, V3D + SEC + HDRS + HELPER + CONV3 + YB), TAILFIX]}
V3D2 = """/* A vector as the sector reader copies it: three words. */
typedef struct SectorV3d {
    f32 x;
    f32 y;
    f32 z;
} SectorV3d;

"""
FINALB = CPV.replace("(R2V3d *)", "(SectorV3d *)")
REPL = {"final": [(FN, V3D2 + HELPER + CONV3 + FINALB), TAILFIX]}

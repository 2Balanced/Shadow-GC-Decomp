"""Wave 52 (R5): fn_80466194 - the link loop as an inline of its own (walker, link and size as its parameters)."""
SCORE = ["fn_80466194"]
OLD = """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, u32 i, u32 j) {
    s32 equal = 1;
    s8 link = descriptor[8];
    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    while (link >= 0) {
        u8 *other = descriptors + link * 0x18;
        u8 *data = *(u8 **)other;
        if (!rwElementEqual(*(u32 *)(other + 4), data + i * linkSize, data + j * linkSize)) {
            equal = 0;
            break;
        }
        link = descriptor[9];
        descriptor++;
        linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    }
    return equal;
}
"""
LOOP = """static inline s32 rwLinksFrom(u8 *descriptors, u8 *p, s8 link, u32 linkSize, u32 i, u32 j) {
    while (link >= 0) {
        u8 *other = descriptors + link * 0x18;
        u8 *data = *(u8 **)other;
        if (!rwElementEqual(*(u32 *)(other + 4), data + i * linkSize, data + j * linkSize)) {
            return 0;
        }
        link = p[9];
        p++;
        linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    }
    return 1;
}

"""
LOOPE = """static inline void rwLinksFromE(s32 *equal, u8 *descriptors, u8 *p, s8 link, u32 linkSize, u32 i, u32 j) {
    while (link >= 0) {
        u8 *other = descriptors + link * 0x18;
        u8 *data = *(u8 **)other;
        if (!rwElementEqual(*(u32 *)(other + 4), data + i * linkSize, data + j * linkSize)) {
            *equal = 0;
            break;
        }
        link = p[9];
        p++;
        linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    }
}

"""
NEW1 = LOOP + """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, u32 i, u32 j) {
    s8 link = descriptor[8];
    return rwLinksFrom(descriptors, descriptor, link, rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4)), i, j);
}
"""
NEW2 = LOOPE + """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, u32 i, u32 j) {
    s32 equal = 1;
    s8 link = descriptor[8];
    rwLinksFromE(&equal, descriptors, descriptor, link, rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4)), i, j);
    return equal;
}
"""
NEW3 = LOOPE + """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, u32 i, u32 j) {
    s32 equal = 1;
    s8 link = descriptor[8];
    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    rwLinksFromE(&equal, descriptors, descriptor, link, linkSize, i, j);
    return equal;
}
"""
REPL = {"n1": [(OLD, NEW1)], "n2": [(OLD, NEW2)], "n3": [(OLD, NEW3)]}
for k in list(REPL):
    REPL[k + "p"] = REPL[k] + [("#include <dolphin/types.h>\n", "#pragma inline_max_size(4096)\n#include <dolphin/types.h>\n")]
SZL = """static inline u32 rwLinkSize(u32 type) {
    u32 size;
    switch (type) {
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
    return size;
}

"""
REPL2 = {}
for k in ("n2", "n3"):
    r = list(REPL[k])
    old, new = r[0]
    new = SZL + new.replace("linkSize = rwElementSize(", "linkSize = rwLinkSize(").replace("u32 linkSize = rwElementSize(", "u32 linkSize = rwLinkSize(").replace("link, rwElementSize(", "link, rwLinkSize(")
    REPL2[k + "L"] = [(old, new)]
    REPL2[k + "Lloop"] = [(old, SZL + r[0][1].replace("        linkSize = rwElementSize(", "        linkSize = rwLinkSize("))]
REPL = REPL2
REPL = {}
SZ = """static inline T rwLinkSize(u32 type) {
    switch (type) {
    case 1: return 1;
    case 2: return 2;
    case 3: return 3;
    case 4: return 4;
    case 6: return 4;
    case 7: return 8;
    case 8: return 12;
    case 9: return 16;
    case 10: return 4;
    default: return 0;
    }
}

"""
for k in ("n2", "n3"):
    old, new = REPL_BASE[k] if False else (OLD, {"n2": NEW2, "n3": NEW3}[k])
    for t in ("s32", "int", "u16", "s16", "u8", "unsigned int"):
        nn = SZ.replace("T", t) + new.replace("rwElementSize(", "rwLinkSize(")
        REPL["%s_%s" % (k, t.replace(" ", "_"))] = [(old, nn)]
        REPL["%s_%s_both" % (k, t.replace(" ", "_"))] = [(old, nn.replace("u32 linkSize", "%s linkSize" % t).replace("s8 link, u32 linkSize", "s8 link, u32 linkSize"))]

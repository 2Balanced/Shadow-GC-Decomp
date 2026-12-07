"""Wave 53 (R5): fn_80466194 - a per-vertex copy of the descriptor (retail's `mr r4,r7`) for the data pointer and the link walk."""
import itertools
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
OLDL = src[src.index("static inline s32 rwLinksEqual("):src.index("/* descriptors is an array of 0x18-byte")]
OLDV = """            for (v = 0; v < vertices; v++) {
                u32 j;
                if (((s32 *)header[0])[v] != -1) continue;
                for (j = v; j < vertices; j++) {
                    if (v == j) continue;
                    if (!rwElementEqual(*(u32 *)(descriptor + 4), *(u8 **)descriptor + v * size,
                                        *(u8 **)descriptor + j * size))
                        continue;
                    if (rwLinksEqual((u8 *)descriptors, descriptor, v, j)) {"""
assert OLDV in src
L_link = """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, s8 link, u32 i, u32 j) {
    s32 equal = 1;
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
def V(dpos, data, linkarg, typ):
    s = "            for (v = 0; v < vertices; v++) {\n                u32 j;\n"
    if dpos == "top":
        s += "                u8 *d = descriptor;\n"
    s += "                if (((s32 *)header[0])[v] != -1) continue;\n"
    if dpos == "after":
        s += "                d = descriptor;\n"
    s += "                for (j = v; j < vertices; j++) {\n                    if (v == j) continue;\n"
    dp = "d" if data == "d" else "descriptor"
    tp = "d" if typ == "d" else "descriptor"
    s += "                    if (!rwElementEqual(*(u32 *)(%s + 4), *(u8 **)%s + v * size,\n                                        *(u8 **)%s + j * size))\n                        continue;\n" % (tp, dp, dp)
    if linkarg == "old":
        s += "                    if (rwLinksEqual((u8 *)descriptors, d, v, j)) {"
    else:
        s += "                    if (rwLinksEqual((u8 *)descriptors, d, (s8)descriptor[8], v, j)) {"
    return s
REPL = {}
for dpos, data, linkarg, typ in itertools.product(("top", "after"), ("d", "o"), ("old", "link"), ("d", "o")):
    new = V(dpos, data, linkarg, typ)
    r = [(OLDV, new)]
    if dpos == "after":
        r.append(("        for (i = 0; i < streams; i++) {\n            u32 size", "        for (i = 0; i < streams; i++) {\n            u8 *d;\n            u32 size"))
    if linkarg == "link":
        r.append((OLDL, L_link))
    REPL["%s_%s_%s_%s" % (dpos, data, linkarg, typ)] = r
REPL["cur"] = []
FA = src.index("u32 *fn_80466194(")
FB = src.index("\n}\n", FA) + 3
FN = src[FA:FB]
R2 = {}
for k, r in REPL.items():
    for pr in ("opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs"):
        s = src
        for o, n in r:
            s = s.replace(o, n)
        a = s.index("u32 *fn_80466194(")
        b = s.index("\n}\n", a) + 3
        s = s[:a] + "#pragma %s off\n" % pr + s[a:b] + "#pragma %s reset\n" % pr + s[b:]
        R2[k + "_" + pr] = [(src, s)]
REPL = R2

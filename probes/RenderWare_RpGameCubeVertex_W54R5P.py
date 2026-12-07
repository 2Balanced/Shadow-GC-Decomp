"""Wave 54 (R5): fn_80466194 - retail's `mr r4,r7` per vertex: a named local assigned from the
strength-reduced stream address (descriptors + i * 0x18, indexed in the source) survives as a copy
because strength reduction runs after copy propagation; the type and the first link are read
through the indexed form (r7), the data and the link walk through the copy (r4, then r24)."""
SCORE = ["fn_80466194"]
src = open("src/RenderWare/RpGameCubeVertex.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
DEF = src[src.index("static inline s32 rwLinksEqual("):src.index("/* descriptors is an array of 0x18-byte")]
a = src.index("    {\n        u8 *descriptor = (u8 *)descriptors;")
b = src.index("    return result;\n}", a)
OLD = src[a:b]
S = "((u8 *)descriptors + i * 0x18)"
INPL = """                    {
                        s32 equal = 1;
                        u8 *walk;
                        s8 link = %(LINK)s[8];
                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        walk = d;
                        while (link >= 0) {
                            u8 *other = (u8 *)descriptors + link * 0x18;
                            u8 *data = *(u8 **)other;
                            if (!rwElementEqual(*(u32 *)(other + 4), data + v * linkSize, data + j * linkSize)) {
                                equal = 0;
                                break;
                            }
                            link = walk[9];
                            walk++;
                            linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        }
                        if (equal) {
                            ((u32 *)result[i * 2])[j] = v;
                            result[i * 2 + 1]--;
                        }
                    }
"""
INL = """                    if (rwLinksEqual((u8 *)descriptors, d, v, j)) {
                        ((u32 *)result[i * 2])[j] = v;
                        result[i * 2 + 1]--;
                    }
"""
def body(walk, dpos, link):
    w = walk % {"LINK": link} if "%(" in walk else walk
    dd = "                u8 *d;\n" if dpos != "top" else ""
    asg = "                d = %s;\n" % S
    return ("    for (i = 0; i < streams; i++) {\n"
            "        u32 size = rwElementSize(*(u32 *)(%s + 4));\n"
            "        u32 v;\n" % S +
            ("        u8 *d;\n" if dpos == "top" else "") +
            "        for (v = 0; v < vertices; v++) {\n"
            "                u32 j;\n" + dd +
            "                if (((s32 *)result[i * 2])[v] != -1) continue;\n" + asg +
            "                for (j = v; j < vertices; j++) {\n"
            "                    if (v == j) continue;\n"
            "                    if (!rwElementEqual(*(u32 *)(%s + 4), *(u8 **)d + v * size,\n"
            "                                        *(u8 **)d + j * size))\n"
            "                        continue;\n" % S + w +
            "                }\n"
            "        }\n"
            "    }\n")
REPL = {}
for dpos in ("v", "top"):
    for lk, link in (("S", S), ("d", "d")):
        REPL["ip_%s_%s" % (dpos, lk)] = [(DEF, ""), (OLD, body(INPL, dpos, link))]
    REPL["inl_%s" % dpos] = [(OLD, body(INL, dpos, None))]
# second round: the link walk's pointer as a local of the inline, assigned after the first size
LDEF = {
 "wl": """static inline s32 rwLinksEqual(u8 *descriptors, u8 *descriptor, u32 i, u32 j) {
    s32 equal = 1;
    s8 link = descriptor[8];
    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    u8 *walk = descriptor;
    while (link >= 0) {
        u8 *other = descriptors + link * 0x18;
        u8 *data = *(u8 **)other;
        if (!rwElementEqual(*(u32 *)(other + 4), data + i * linkSize, data + j * linkSize)) {
            equal = 0;
            break;
        }
        link = walk[9];
        walk++;
        linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));
    }
    return equal;
}

""",
}
LDEF["wl2"] = LDEF["wl"].replace("    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));\n    u8 *walk = descriptor;\n",
    "    u32 linkSize;\n    u8 *walk;\n    linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));\n    walk = descriptor;\n")
LDEF["wl3"] = LDEF["wl"].replace("    s32 equal = 1;\n    s8 link = descriptor[8];\n", "    s8 link = descriptor[8];\n    s32 equal = 1;\n")
LDEF["wl4"] = LDEF["wl2"].replace("data + i * linkSize, data + j * linkSize", "data + linkSize * i, data + linkSize * j")
for k, dfn in LDEF.items():
    for dpos in ("v", "top"):
        REPL["%s_%s" % (k, dpos)] = [(DEF, dfn), (OLD, body(INL, dpos, None))]
        REPL["%s_%sS" % (k, dpos)] = [(DEF, dfn), (OLD, body(INL.replace("descriptors, d, v, j", "descriptors, %s, v, j" % S), dpos, None))]
# third round: linkSize kept apart from the switch results (retail's mr r27,r21 after both)
B3 = body(INL.replace("descriptors, d, v, j", "descriptors, %s, v, j" % S), "top", None)
for t in ("s32", "int", "unsigned int", "u32 const", "long", "u8", "register u32", "volatile_no"):
    if t == "volatile_no":
        continue
    d2 = LDEF["wl"].replace("    u32 linkSize = rw", "    %s linkSize = rw" % t)
    REPL["t_%s" % t.replace(" ", "_")] = [(DEF, d2), (OLD, B3)]
d2 = LDEF["wl"].replace("    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));\n", "    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4)) + 0;\n")
REPL["plus0"] = [(DEF, d2), (OLD, B3)]
d2 = LDEF["wl"].replace("linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));\n    }", "{ u32 s = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4)); linkSize = s; }\n    }")
REPL["tmp2"] = [(DEF, d2), (OLD, B3)]
d3 = d2.replace("    u32 linkSize = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4));\n", "    u32 linkSize;\n    { u32 s = rwElementSize(*(u32 *)(descriptors + link * 0x18 + 4)); linkSize = s; }\n")
REPL["tmp12"] = [(DEF, d3), (OLD, B3)]
for pr in ("opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes", "opt_loop_invariants"):
    REPL["pr_" + pr] = [(DEF, "#pragma %s off\n" % pr), (OLD, B3), ("u32 fn_8046693C(", "#pragma %s reset\nu32 fn_8046693C(" % pr),
                        ("/* descriptors is an array of 0x18-byte", LDEF["wl"] + "/* descriptors is an array of 0x18-byte")]
# fourth round: in place (no definition), the compared addresses computed ahead of the compare
IP4 = """                    {
                        s32 equal = 1;
                        u8 *walk;
                        s8 link = %s[8];
                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        walk = d;
                        while (link >= 0) {
                            u8 *other = (u8 *)descriptors + link * 0x18;
                            u8 *data = *(u8 **)other;
                            u8 *a = data + v * linkSize;
                            u8 *b = data + j * linkSize;
                            if (!rwElementEqual(*(u32 *)(other + 4), a, b)) {
                                equal = 0;
                                break;
                            }
                            link = walk[9];
                            walk++;
                            linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
                        }
                        if (equal) {
                            ((u32 *)result[i * 2])[j] = v;
                            result[i * 2 + 1]--;
                        }
                    }
""" % S
REPL["ip4"] = [(DEF, ""), (OLD, body(IP4, "top", None))]
REPL["ip4b"] = [(DEF, ""), (OLD, body(IP4.replace("                            u8 *a = data + v * linkSize;\n                            u8 *b = data + j * linkSize;\n",
    "                            u8 *b = data + j * linkSize;\n                            u8 *a = data + v * linkSize;\n"), "top", None))]
REPL["ip4c"] = [(DEF, ""), (OLD, body(IP4.replace("                            u8 *a = data + v * linkSize;\n                            u8 *b = data + j * linkSize;\n",
    "                            u8 *a;\n                            u8 *b;\n                            a = data + v * linkSize;\n                            b = data + j * linkSize;\n"), "top", None))]
# fifth round: keep the in-loop size copy
LOOPEND = """                            link = walk[9];
                            walk++;
                            linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));
"""
assert LOOPEND in IP4
V5 = {
 "s_blk": LOOPEND.replace("                            linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n",
    "                            { u32 s = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4)); linkSize = s; }\n"),
 "ptr": LOOPEND.replace("walk[9];\n                            walk++;", "walk[9];\n                            ++walk;"),
 "walk8": LOOPEND.replace("link = walk[9];\n                            walk++;", "walk++;\n                            link = walk[8];"),
}
for k, le in V5.items():
    REPL["ip5_" + k] = [(DEF, ""), (OLD, body(IP4.replace(LOOPEND, le), "top", None))]
REPL["ip5_sz_blk"] = [(DEF, ""), (OLD, body(IP4.replace(LOOPEND, V5["s_blk"]).replace("                        u32 linkSize = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4));\n",
    "                        u32 linkSize;\n                        { u32 s = rwElementSize(*(u32 *)((u8 *)descriptors + link * 0x18 + 4)); linkSize = s; }\n"), "top", None))]
for pr in ("opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes"):
    REPL["ip5_pr_" + pr] = [(DEF, "#pragma %s off\n" % pr), (OLD, body(IP4, "top", None)), ("u32 fn_8046693C(", "#pragma %s reset\nu32 fn_8046693C(" % pr)]
    REPL["ip5_prs_" + pr] = [(DEF, "#pragma %s off\n" % pr), (OLD, body(IP4.replace(LOOPEND, V5["s_blk"]), "top", None)), ("u32 fn_8046693C(", "#pragma %s reset\nu32 fn_8046693C(" % pr)]

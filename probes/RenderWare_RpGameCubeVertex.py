"""RenderWare/RpGameCubeVertex.c (wave 42): fn_80465CDC (index renumbering after a weld). Retail keeps
the remapped index live in r12 through the counting loop and pushes the row counter to r25."""
IN = """        for (j = 0; j < numIndices; j++) {
            u16 index = *src;
            u32 below = 0;
            u16 k;
            if (remap[index] != -1) {
                index = remap[index];
            }
            for (k = 0; k < index; k++) {
                if (remap[k] != -1) {
                    below++;
                }
            }
            src++;
            *dst = index - below;
            dst++;
        }
"""
def v(t):
    return [(IN, t)]
REPL = {
    "base": [],
    "below_u16": v(IN.replace("u32 below = 0;", "u16 below = 0;")),
    "store_cast": v(IN.replace("*dst = index - below;", "*dst = (u16)(index - below);")),
    "dst_post": v(IN.replace("            *dst = index - below;\n            dst++;\n", "            *dst++ = index - below;\n")),
    "k_u32": v(IN.replace("            u16 k;\n", "            u32 k;\n")),
    "below_s32": v(IN.replace("u32 below = 0;", "s32 below = 0;")),
    "src_post": v(IN.replace("            u16 index = *src;\n", "            u16 index = *src++;\n").replace("            src++;\n", "")),
    "decl_order": v(IN.replace("""            u16 index = *src;
            u32 below = 0;
            u16 k;
""", """            u32 below = 0;
            u16 k;
            u16 index = *src;
""")),
    "dec": v(IN.replace("            *dst = index - below;\n", "            index -= below;\n            *dst = index;\n")),
}
SCORE = ["fn_80465CDC"]

ANCH = "u16 **fn_80465CDC(RpGCIndexRemap *remaps, u16 **indexLists, u32 count, u32 numIndices) {\n"
HELP = """/* The number of welded (remapped) vertices below an index. */
static inline u32 WeldedBelow(const s32 *remap, u16 index) {
    u32 below = 0;
    u16 k;
    for (k = 0; k < index; k++) {
        if (remap[k] != -1) {
            below++;
        }
    }
    return below;
}

"""
IN2 = """        for (j = 0; j < numIndices; j++) {
            u16 index = *src;
            if (remap[index] != -1) {
                index = remap[index];
            }
            src++;
            *dst = index - WeldedBelow(remap, index);
            dst++;
        }
"""
REPL["helper"] = [(ANCH, HELP + ANCH), (IN, IN2)]
REPL["helper_b"] = [(ANCH, HELP + ANCH), (IN, IN2.replace("            src++;\n            *dst = index - WeldedBelow(remap, index);\n",
    "            *dst = index - WeldedBelow(remap, index);\n            src++;\n"))]
REPL["helper_local"] = [(ANCH, HELP + ANCH), (IN, """        for (j = 0; j < numIndices; j++) {
            u16 index = *src;
            u32 below;
            if (remap[index] != -1) {
                index = remap[index];
            }
            below = WeldedBelow(remap, index);
            src++;
            *dst = index - below;
            dst++;
        }
""")]
REPL["helper_s32"] = [(ANCH, HELP.replace("static inline u32 WeldedBelow(const s32 *remap, u16 index)", "static inline u32 WeldedBelow(s32 *remap, u16 index)") + ANCH), (IN, IN2)]

REPL["sub_u16b"] = v(IN.replace("*dst = index - below;", "*dst = index - (u16)below;"))
REPL["sub_both"] = v(IN.replace("*dst = index - below;", "*dst = (u16)index - (u16)below;"))
REPL["neg_add"] = v(IN.replace("*dst = index - below;", "*dst = -below + index;"))
REPL["store_then_sub"] = v(IN.replace("            *dst = index - below;\n", "            *dst = index;\n            *dst -= below;\n"))
REPL["idx_u32"] = v(IN.replace("            u16 index = *src;\n", "            u32 index = *src;\n").replace("                index = remap[index];\n", "                index = (u16)remap[index];\n").replace("for (k = 0; k < index; k++)", "for (k = 0; k < (u16)index; k++)"))
REPL["new_var"] = v("""        for (j = 0; j < numIndices; j++) {
            u16 index = *src;
            u32 below = 0;
            u16 k;
            u16 target = index;
            if (remap[index] != -1) {
                target = remap[index];
            }
            for (k = 0; k < target; k++) {
                if (remap[k] != -1) {
                    below++;
                }
            }
            src++;
            *dst = target - below;
            dst++;
        }
""")

# Round 3: the renumbering of one list as an inline helper (its locals numbered after the caller's).
OUTER = """    for (i = 0; i < count; i++) {
        s32 *remap = remaps[i].remap;
        u16 *src = indexLists[i];
        u16 *dst = rows[i];
        u32 j;
""" + IN + """    }
"""
HELP2 = """/* Renumbers one index list after a weld. */
static inline void RenumberIndices(u16 *dst, const u16 *src, const s32 *remap, u32 numIndices) {
    u32 j;
""" + IN.replace("        ", "    ", 1) + """}

"""
REPL["renum_helper"] = [(ANCH, HELP2 + ANCH), (OUTER, """    for (i = 0; i < count; i++) {
        RenumberIndices(rows[i], indexLists[i], remaps[i].remap, numIndices);
    }
""")]
HELP3 = HELP2.replace("static inline void RenumberIndices(u16 *dst, const u16 *src, const s32 *remap, u32 numIndices)",
                      "static inline void RenumberIndices(const s32 *remap, const u16 *src, u16 *dst, u32 numIndices)")
REPL["renum_helper2"] = [(ANCH, HELP3 + ANCH), (OUTER, """    for (i = 0; i < count; i++) {
        RenumberIndices(remaps[i].remap, indexLists[i], rows[i], numIndices);
    }
""")]

HELP4 = """/* An index after a weld: redirected where its vertex was welded, then lowered by the number of
 * welded vertices below it. */
static inline u16 RemapIndex(const s32 *remap, u16 index) {
    u32 below = 0;
    u16 k;
    if (remap[index] != -1) {
        index = remap[index];
    }
    for (k = 0; k < index; k++) {
        if (remap[k] != -1) {
            below++;
        }
    }
    return index - below;
}

"""
IN4 = """        for (j = 0; j < numIndices; j++) {
            *dst = RemapIndex(remap, *src);
            src++;
            dst++;
        }
"""
REPL["remap_index"] = [(ANCH, HELP4 + ANCH), (IN, IN4)]
IN5 = """        for (j = 0; j < numIndices; j++) {
            *dst++ = RemapIndex(remap, *src++);
        }
"""
REPL["remap_index2"] = [(ANCH, HELP4 + ANCH), (IN, IN5)]
REPL["remap_index_helper"] = [(ANCH, HELP4 + HELP2.replace(IN.replace("        ", "    ", 1), IN4.replace("        ", "    ", 1)) + ANCH), (OUTER, """    for (i = 0; i < count; i++) {
        RenumberIndices(rows[i], indexLists[i], remaps[i].remap, numIndices);
    }
""")]

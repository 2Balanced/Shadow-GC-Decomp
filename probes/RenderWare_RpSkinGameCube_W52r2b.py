"""Wave 52 (R2): fn_8044DE74 - colsim wants the used-bone loop's id numbered among the inlined
fn_8044DD1C's locals: the loop as an inline function."""
SCORE = ["fn_8044DE74"]
orig = open("src/RenderWare/RpSkinGameCube.c", encoding="utf-8", newline="").read().replace("\r\n", "\n")
OLD = """    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {
        u32 i;
        u32 id;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
    }
"""
assert OLD in orig
A = "/* Render callback: sets up the vertex format and the lighting, then draws the display list of\n"
def V(locs, sig, call, init="i = 0, id = 0"):
    inl = ("static inline void SkinLoadUsedBones(%s) {\n%s\n    for (%s; i < skin->numUsedBones; i++) {\n"
           "        fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,\n"
           "                    (node->flags >> 4) & 1);\n        id += 3;\n    }\n}\n\n") % (sig, locs, init)
    new = "    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n        %s\n    }\n" % call
    return [(OLD, new), (A, inl + A)]
S = "R2Skin *skin, R2GxNodeData *node"
REPL = {
 "iid": V("    u32 i;\n    u32 id;\n", S, "SkinLoadUsedBones(skin, node);"),
 "idi": V("    u32 id;\n    u32 i;\n", S, "SkinLoadUsedBones(skin, node);"),
 "pi": V("    u32 id;\n", S + ", u32 i", "SkinLoadUsedBones(skin, node, 0);", "id = 0"),
 "pid": V("", S + ", u32 i, u32 id", "SkinLoadUsedBones(skin, node, 0, 0);", ""),
 "pdi": V("", S + ", u32 id, u32 i", "SkinLoadUsedBones(skin, node, 0, 0);", ""),
 "pd": V("    u32 i;\n", S + ", u32 id", "SkinLoadUsedBones(skin, node, 0);", "i = 0"),
}
REPL["base"] = []
SCORE = ["fn_8044DE74", "fn_8044DD1C"]
D0 = """    u32 bone;
    u32 count;
    u8 i;
    u32 start;
    u32 numRuns;
    u32 id;
    u32 j;
    const u8 *counts;
"""
DV = {"b": "    u32 bone;\n", "c": "    u32 count;\n", "i": "    u8 i;\n", "s": "    u32 start;\n", "n": "    u32 numRuns;\n",
      "d": "    u32 id;\n", "j": "    u32 j;\n", "k": "    const u8 *counts;\n"}
for o in ("sndjkbic", "sndjkbci", "kjdnsbic"):
    REPL["dd_" + o] = [(D0, "".join(DV[c] for c in o))]

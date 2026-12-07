"""Wave 56 (R6): fn_8044DE74 - the used-bone loop (colsim with the two expansions solved: its id wants
a number above both fn_8044DD1C expansions and below the inlined fn_8044DC4C's flag)."""
import os
SCORE = ["fn_8044DE74"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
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
assert OLD in _src
ANCH = "/* Render callback: sets up the vertex format and the lighting, then draws the display list of\n"
def inl(params, locs, init, flag):
    return """static inline void SkinLoadUsedBones(%s) {
%s
    for (%s; i < skin->numUsedBones; i++) {
        fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id, %s);
        id += 3;
    }
}

""" % (params, locs, init, flag)
FL = "(node->flags >> 4) & 1"
V = {
 "iu": ("R2Skin *skin, R2GxNodeData *node", "    u32 i;\n    u32 id;\n", "i = 0, id = 0", FL, "skin, node"),
 "ui": ("R2Skin *skin, R2GxNodeData *node", "    u32 id;\n    u32 i;\n", "i = 0, id = 0", FL, "skin, node"),
 "pid": ("R2Skin *skin, R2GxNodeData *node, u32 id", "    u32 i;\n", "i = 0, id = 0", FL, "skin, node, 0"),
 "pid0": ("R2Skin *skin, R2GxNodeData *node, u32 id", "    u32 i;\n", "i = 0", FL, "skin, node, 0"),
 "pidi": ("R2Skin *skin, R2GxNodeData *node, u32 id, u32 i", "", "i = 0, id = 0", FL, "skin, node, 0, 0"),
 "piid": ("R2Skin *skin, R2GxNodeData *node, u32 i, u32 id", "", "i = 0, id = 0", FL, "skin, node, 0, 0"),
 "pi": ("R2Skin *skin, R2GxNodeData *node, u32 i", "    u32 id;\n", "i = 0, id = 0", FL, "skin, node, 0"),
}
REPL = {}
for k, (p, l, i0, f, args) in V.items():
    REPL[k] = [(OLD, "    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n        SkinLoadUsedBones(%s);\n    }\n" % args),
               (ANCH, inl(p, l, i0, f) + ANCH)]
# id as the caller's own local (written in both places), the loop counter a block local
REPL["cid"] = [(OLD, OLD.replace("        u32 id;\n", "")),
               ("    R2Skin *skin;\n\n    instance = &node", "    R2Skin *skin;\n    u32 id;\n\n    instance = &node")]

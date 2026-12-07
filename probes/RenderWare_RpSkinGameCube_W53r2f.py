"""Wave 53 (R2): fn_8044DE74 - the used-bone loop as a static inline of its own (colsim wants the
id numbered above the inlined fn_8044DD1C's locals, as an expansion's local)."""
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
assert ANCH in _src
def V(locs, params, call, body_flag):
    inl = """static inline void SkinLoadUsedBones(%s) {
%s
    for (i = 0, id = 0; i < skin->numUsedBones; i++) {
        fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id, %s);
        id += 3;
    }
}

""" % (params, locs, body_flag)
    return [(OLD, "    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n        %s;\n    }\n" % call), (ANCH, inl + ANCH)]
IU = "    u32 i;\n    u32 id;\n"; UI = "    u32 id;\n    u32 i;\n"
REPL = {
 "n_iu": V(IU, "R2Skin *skin, R2GxNodeData *node", "SkinLoadUsedBones(skin, node)", "(node->flags >> 4) & 1"),
 "n_ui": V(UI, "R2Skin *skin, R2GxNodeData *node", "SkinLoadUsedBones(skin, node)", "(node->flags >> 4) & 1"),
 "f_iu": V(IU, "R2Skin *skin, s32 normals", "SkinLoadUsedBones(skin, (node->flags >> 4) & 1)", "normals"),
 "f_ui": V(UI, "R2Skin *skin, s32 normals", "SkinLoadUsedBones(skin, (node->flags >> 4) & 1)", "normals"),
}
REPL["cur"] = []

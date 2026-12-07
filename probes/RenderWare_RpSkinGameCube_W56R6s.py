"""Wave 56 (R6): fn_8044DE74 on W56R6q's f_isndjNcbp_0 (6 rows: the used-bone loop's id and flag
swapped; colsim wants the id numbered among the 0x84 branch's twin, between its bone and its flag):
the used-bone loop's locals in other places and orders, the flag in a local."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6q.py").read())
BASE = REPL["f_isndjNcbp_0"]
UB = """    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {
        u32 i;
        u32 id;

        for (i = 0, id = 0; i < skin->numUsedBones; i++) {
            fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id,
                        (node->flags >> 4) & 1);
            id += 3;
        }
    }
"""
assert UB in _src
TOP = "    R2Skin *skin;\n\n    instance = &node"
def U(new, top=None):
    r = BASE + [(UB, new)]
    if top:
        r.append((TOP, top))
    return r
REPL = {"base": BASE}
REPL["swap"] = U(UB.replace("        u32 i;\n        u32 id;\n", "        u32 id;\n        u32 i;\n"))
NL = UB.replace("        u32 id;\n", "        u32 id;\n        s32 normals;\n").replace(
    "            fn_8044DC4C(", "            normals = (node->flags >> 4) & 1;\n            fn_8044DC4C(").replace(
    "id,\n                        (node->flags >> 4) & 1);", "id, normals);")
REPL["nl"] = U(NL)
REPL["nl_first"] = U(NL.replace("        u32 i;\n        u32 id;\n        s32 normals;\n", "        s32 normals;\n        u32 i;\n        u32 id;\n"))
REPL["nl_mid"] = U(NL.replace("        u32 i;\n        u32 id;\n        s32 normals;\n", "        u32 i;\n        s32 normals;\n        u32 id;\n"))
NOID = UB.replace("        u32 id;\n", "")
for pos, top in [("first", "    R2Skin *skin;\n\n    instance = &node"),]:
    pass
REPL["top_last"] = U(NOID, "    R2Skin *skin;\n    u32 id;\n\n    instance = &node")
REPL["top_first"] = U(NOID) + [("R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {\n    R2Matrix *ltm;\n",
                                  "R2Atomic *fn_8044DE74(R2Atomic *atomic, R2GxNodeData *node) {\n    u32 id;\n    R2Matrix *ltm;\n")]
NOI = UB.replace("        u32 i;\n        u32 id;\n\n", "")
REPL["both_top"] = U(NOI, "    R2Skin *skin;\n    u32 i;\n    u32 id;\n\n    instance = &node")
REPL["both_top_s"] = U(NOI, "    R2Skin *skin;\n    u32 id;\n    u32 i;\n\n    instance = &node")
REPL["sep_init"] = U(UB.replace("        for (i = 0, id = 0; i <", "        id = 0;\n        for (i = 0; i <"))
REPL["sep_init2"] = U(UB.replace("        for (i = 0, id = 0; i <", "        i = 0;\n        id = 0;\n        for (; i <"))
REPL["id_inc_first"] = U(UB.replace("        for (i = 0, id = 0; i < skin->numUsedBones; i++) {", "        for (i = 0, id = 0; i < skin->numUsedBones; i++, id += 3) {").replace("            id += 3;\n", ""))

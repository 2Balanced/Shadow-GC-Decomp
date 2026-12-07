"""Wave 56 (R6): fn_8044DE74 on W56R6q's f_isndjNcbp_0 (6 rows: the used-bone loop's id and flag
swapped): W56R6m's used-bone loop spellings, plus an inline taking the flags word with the normals
flag a local after the counters (as the else branch's twin)."""
exec(open("probes/RenderWare_RpSkinGameCube_W56R6q.py").read())
BASE = REPL["f_isndjNcbp_0"]
QREPL = dict(REPL)
exec(open("probes/RenderWare_RpSkinGameCube_W56R6m.py").read())
MREPL = dict(REPL)
REPL = {"base": BASE}
for k, r in MREPL.items():
    REPL["m_" + k] = BASE + r
def inl2(params, locs, init, pre, flag, args):
    s = """static inline void SkinLoadUsedBones(%s) {
%s
%s    for (%s; i < skin->numUsedBones; i++) {
        fn_8044DC4C((R2Matrix *)lbl_8056D708.matrixCache + skin->usedBones[i], id, %s);
        id += 3;
    }
}

""" % (params, locs, pre, init, flag)
    return BASE + [(OLD, "    if (skin->maxWeights == 1 && skin->split.numMeshes == 0) {\n        SkinLoadUsedBones(%s);\n    }\n" % args),
                   (ANCH, s + ANCH)]
NPRE = "    normals = (flags >> 4) & 1;\n"
for lo in ["iuN", "uiN", "Niu", "Nui", "iNu", "uNi"]:
    D = {"i": "    u32 i;\n", "u": "    u32 id;\n", "N": "    s32 normals;\n"}
    locs = "".join(D[c] for c in lo)
    REPL["fl_" + lo] = inl2("R2Skin *skin, u32 flags", locs, "i = 0, id = 0", NPRE, "normals", "skin, node->flags")
    REPL["fp_" + lo.replace("N", "")] = inl2("R2Skin *skin, s32 normals", locs.replace("    s32 normals;\n", ""),
                                            "i = 0, id = 0", "", "normals", "skin, (node->flags >> 4) & 1")

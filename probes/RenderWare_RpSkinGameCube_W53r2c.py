"""Wave 53 (R2): fn_8044D344's first branch: colsim wants matrices and numUsedBones numbered above
the temporaries (inline values) and usedBones > i > last among the named locals."""
import os
SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
SIG = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {"
a = _src.index(SIG)
b = _src.index("        } else if (hierarchy->flags & 0x4000) {", a)
OLD = _src[a:b]
HEAD = SIG + "\n    if (hierarchy != NULL) {\n        if (hierarchy->flags & 0x2) {\n"
COND = """            if (skin->maxWeights > 1 || skin->unk2C == 3) {
                inverse.flags = 0;
                fn_8047F0B0(&inverse, ltm);
                last = &inverse;
            } else {
                last = &lbl_805E31CC;
            }
"""
DL = {"u": "            const u8 *usedBones;\n", "i": "            u32 i;\n", "l": "            const R2Matrix *last;\n",
      "m": "            const R2Matrix *matrices;\n", "n": "            u32 numUsedBones;\n", "t": "            const R2Matrix *boneLTM;\n",
      "2": "            const u8 *b2;\n", "3": "            const u8 *b3;\n", "w": "            R2Matrix boneToWorld;\n", "v": "            R2Matrix inverse;\n"}
LOOP_INL = """static inline void SkinBoneLoop(R2Matrix *out, R2HAnimHierarchy *hierarchy, const u8 **usedBones, u32 *i,
                                const R2Matrix **last, R2Matrix *boneToWorld, %s) {
%s    const R2Matrix *boneLTM;

    b2 = *usedBones;
    b3 = *usedBones;
    for (*i = 0; *i < numUsedBones; (*i)++, b3++, b2++, (*usedBones)++) {
        boneToWorld->flags = 0;
        boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[**usedBones].frame);
        fn_8047EBB8(boneToWorld, &matrices[*b2], boneLTM);
        fn_8047EBB8(&out[*b3], boneToWorld, *last);
    }
}

"""
def V(decl, params, inlocs, args):
    inl = LOOP_INL % (params, "".join("    const u8 *%s;\n" % x for x in inlocs))
    body = HEAD + "".join(DL[c] for c in decl) + "\n" + COND + "            usedBones = skin->usedBones;\n" + \
        "            SkinBoneLoop(out, hierarchy, &usedBones, &i, &last, &boneToWorld, %s);\n" % args
    return [(OLD, inl + body)]
P_MN = "const R2Matrix *matrices, u32 numUsedBones"
P_NM = "u32 numUsedBones, const R2Matrix *matrices"
REPL = {
 "a": V("vwuil", P_MN, ["b2", "b3"], "skin->matrices, skin->numUsedBones"),
 "b": V("vwuil", P_MN, ["b3", "b2"], "skin->matrices, skin->numUsedBones"),
 "c": V("vwuil", P_NM, ["b2", "b3"], "skin->numUsedBones, skin->matrices"),
 "d": V("vwlui", P_MN, ["b2", "b3"], "skin->matrices, skin->numUsedBones"),
}

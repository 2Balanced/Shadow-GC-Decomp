"""Wave 53 (R2): fn_8044D344 - the used-bone list walked by the pointer it is loaded into, read for
the bone's frame; the matrix and the output indexed off a second copy by the counter and a second
counter (two strength-reduced pointers stepped after the counter, the walked pointer last)."""
import os
SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
OLD = """            usedBones = skin->usedBones;
            matrices = skin->matrices;
            numUsedBones = skin->numUsedBones;
            {
                const u8 *b2 = usedBones;
                const u8 *b3 = usedBones;
                for (i = 0; i < numUsedBones; i++) {
                    boneToWorld.flags = 0;
                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[*usedBones].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[*b2], boneLTM);
                    fn_8047EBB8(&out[*b3], &boneToWorld, last);
                    b3++;
                    b2++;
                    usedBones++;
                }
            }
"""
assert OLD in _src
D0 = "            u32 i;\n"
def V(init, loop, m, o, decl="            u32 j;\n            const u8 *bones;\n"):
    new = init + """            matrices = skin->matrices;
            numUsedBones = skin->numUsedBones;
""" + loop + """                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[*usedBones].frame);
                fn_8047EBB8(&boneToWorld, &matrices[%s], boneLTM);
                fn_8047EBB8(&out[%s], &boneToWorld, last);
            }
""" % (m, o)
    return [(OLD, new), (D0, D0 + decl)]
I1 = "            usedBones = skin->usedBones;\n            bones = usedBones;\n"
I2 = "            bones = skin->usedBones;\n            usedBones = bones;\n"
I3 = "            usedBones = bones = skin->usedBones;\n"
LA = "            for (i = 0, j = 0; i < numUsedBones; i++, j++, usedBones++) {\n"
LB = "            for (j = 0, i = 0; i < numUsedBones; i++, j++, usedBones++) {\n"
REPL = {
 "a1": V(I1, LA, "bones[j]", "bones[i]"),
 "a2": V(I2, LA, "bones[j]", "bones[i]"),
 "a3": V(I3, LA, "bones[j]", "bones[i]"),
 "b1": V(I1, LA, "bones[i]", "bones[j]"),
 "c1": V(I1, LB, "bones[j]", "bones[i]"),
 "d1": V(I1, "            for (i = 0; i < numUsedBones; i++, usedBones++) {\n", "bones[i]", "bones[i]", decl="            const u8 *bones;\n"),
}
import random
BASE = V(I1, LA, "bones[j]", "bones[i]")
D1 = """            R2Matrix inverse;
            R2Matrix boneToWorld;
            const R2Matrix *last;
            const u8 *usedBones;
            u32 i;
            u32 j;
            const u8 *bones;
            const R2Matrix *matrices;
            u32 numUsedBones;
            const R2Matrix *boneLTM;
"""
DL = {"v": "            R2Matrix inverse;\n", "w": "            R2Matrix boneToWorld;\n", "l": "            const R2Matrix *last;\n",
      "u": "            const u8 *usedBones;\n", "i": "            u32 i;\n", "j": "            u32 j;\n", "b": "            const u8 *bones;\n",
      "m": "            const R2Matrix *matrices;\n", "n": "            u32 numUsedBones;\n", "t": "            const R2Matrix *boneLTM;\n"}
def P(order):
    (o1, n1), (o2, n2) = BASE
    full = _src.replace(o1, n1, 1).replace(o2, n2, 1)
    assert D1 in full
    return [(o1, n1), (o2, n2), (D1, "".join(DL[c] for c in order))]
random.seed(53)
REPL = {}
for _ in range(150):
    p = list("luijbmnt"); random.shuffle(p)
    o = "vw" + "".join(p)
    REPL["p_" + o] = P(o)
BEST = P("vwtbjuilmn")
def Q(*pairs):
    r = list(BEST)
    (o1, n1) = r[0]
    for a, b in pairs:
        assert a in n1, a
        n1 = n1.replace(a, b)
    r[0] = (o1, n1)
    return r
MN = "            matrices = skin->matrices;\n            numUsedBones = skin->numUsedBones;\n"
REPL = {"best": BEST,
 "cm": Q((MN, ""), ("i < numUsedBones", "i < ((const R2Skin *)skin)->numUsedBones"), ("&matrices[bones[j]]", "&((const R2Skin *)skin)->matrices[bones[j]]")),
 "cm_m": Q((MN, "            numUsedBones = skin->numUsedBones;\n"), ("&matrices[bones[j]]", "&((const R2Skin *)skin)->matrices[bones[j]]")),
 "cm_n": Q((MN, "            matrices = skin->matrices;\n"), ("i < numUsedBones", "i < ((const R2Skin *)skin)->numUsedBones")),
}
SIGX = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {"
PRO = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy);"
CM = REPL["cm"]
def W(*extra):
    return list(CM) + list(extra)
REPL = {
 "cm_pa": W((SIGX, "#pragma opt_pointer_analysis on\n" + SIGX)),
 "cm_const": W((SIGX, SIGX.replace("R2Skin *skin", "const R2Skin *skin")), (PRO, PRO.replace("R2Skin *skin", "const R2Skin *skin"))),
 "plain_in_loop": Q((MN, ""), ("i < numUsedBones", "i < skin->numUsedBones"), ("&matrices[bones[j]]", "&skin->matrices[bones[j]]")),
}
REPL["plain_pa"] = REPL["plain_in_loop"] + [(SIGX, "#pragma opt_pointer_analysis on\n" + SIGX)]
REPL["cm_const_pa"] = REPL["cm_const"] + [(SIGX.replace("R2Skin *skin", "const R2Skin *skin"), "#pragma opt_pointer_analysis on\n" + SIGX.replace("R2Skin *skin", "const R2Skin *skin"))]
CC = REPL["cm_const"]
B2 = """                const u8 *usedBones = skin->usedBones;
                u32 i;
                const R2Matrix *matrices = skin->matrices;
                u32 numUsedBones = skin->numUsedBones;

                for (i = 0; i < numUsedBones; i++) {
                    u32 bone = usedBones[i];
                    fn_8047EBB8(&out[bone], &matrices[bone], &hierarchy->matrixArray[bone]);
                }
"""
assert B2 in _src
def B(new):
    return list(CC) + [(B2, new)]
REPL = {"cc": CC,
 "b_m": B(B2.replace("                const R2Matrix *matrices = skin->matrices;\n", "").replace("&matrices[bone]", "&skin->matrices[bone]")),
 "b_n": B(B2.replace("                u32 numUsedBones = skin->numUsedBones;\n", "").replace("i < numUsedBones", "i < skin->numUsedBones")),
 "b_mn": B(B2.replace("                const R2Matrix *matrices = skin->matrices;\n", "").replace("&matrices[bone]", "&skin->matrices[bone]").replace("                u32 numUsedBones = skin->numUsedBones;\n", "").replace("i < numUsedBones", "i < skin->numUsedBones")),
 "b_u": B(B2.replace("                const u8 *usedBones = skin->usedBones;\n", "").replace("usedBones[i]", "skin->usedBones[i]")),
 "b_um": B(B2.replace("                const u8 *usedBones = skin->usedBones;\n", "").replace("usedBones[i]", "skin->usedBones[i]").replace("                const R2Matrix *matrices = skin->matrices;\n", "").replace("&matrices[bone]", "&skin->matrices[bone]")),
}

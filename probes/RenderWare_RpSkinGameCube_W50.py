"""Wave 50 (R2): fn_8044D344, retail's first bone loop keeps three induction pointers over the
used-bone list (one per usedBones[i] read) and re-forms the zero of boneToWorld.flags inside the
loop."""
import os

SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8").read()
_a = _src.index("void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]


def v(*pairs, pre="", post=""):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, pre + fn + post)]


def prag(p):
    return v(pre="#pragma %s\n" % p, post="#pragma %s reset\n" % p.split()[0])


REPL = {
    "cur": [],
    "cs_off": prag("opt_common_subs off"),
    "li_off": prag("opt_loop_invariants off"),
}

L0 = """            usedBones = skin->usedBones;
            matrices = skin->matrices;
            numUsedBones = skin->numUsedBones;
            for (i = 0; i < numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &matrices[usedBones[i]], boneLTM);
                fn_8047EBB8(&out[usedBones[i]], &boneToWorld, last);
            }
"""
def L(body):
    return v((L0, body))

REPL.update({
    "skin_all": L("""            for (i = 0; i < skin->numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[skin->usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &skin->matrices[skin->usedBones[i]], boneLTM);
                fn_8047EBB8(&out[skin->usedBones[i]], &boneToWorld, last);
            }
"""),
    "skin_used": L("""            matrices = skin->matrices;
            numUsedBones = skin->numUsedBones;
            for (i = 0; i < numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[skin->usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &matrices[skin->usedBones[i]], boneLTM);
                fn_8047EBB8(&out[skin->usedBones[i]], &boneToWorld, last);
            }
"""),
    "skin_used_num": L("""            matrices = skin->matrices;
            for (i = 0; i < skin->numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[skin->usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &matrices[skin->usedBones[i]], boneLTM);
                fn_8047EBB8(&out[skin->usedBones[i]], &boneToWorld, last);
            }
"""),
})

INL = "static inline u32 SkinUsedBone(const u8 *bones, u32 i) { return bones[i]; }\n"
INL2 = "static inline const u8 *SkinBones(const u8 *bones) { return bones; }\n"
REPL.update({
    "inl_bone": v((L0, L0.replace("usedBones[i]", "SkinUsedBone(usedBones, i)")), pre=INL),
    "inl_bone_skin": v((L0, L0.replace("usedBones[i]", "SkinUsedBone(skin->usedBones, i)").replace("            usedBones = skin->usedBones;\n", "")), pre=INL),
    "inl_ptr": v((L0, L0.replace("usedBones[i]", "SkinBones(usedBones)[i]")), pre=INL2),
})

INL3 = "static inline u32 SkinUsedBone(const u8 *bones, u32 i) { bones += i; return *bones; }\n"
L1 = L0.replace("usedBones[i]", "SkinUsedBone(usedBones, i)")
REPL.update({
    "inl_wr": v((L0, L1), pre=INL3),
    "inl_wr_23": v((L0, L0.replace("usedBones[i]]", "SkinUsedBone(usedBones, i)]")), pre=INL3),
    "blockcopy": v((L0, L0.replace("                boneToWorld.flags = 0;\n", "                const u8 *b1 = usedBones;\n                const u8 *b2 = usedBones;\n                const u8 *b3 = usedBones;\n                boneToWorld.flags = 0;\n").replace("nodeInfo[usedBones[i]]", "nodeInfo[b1[i]]").replace("matrices[usedBones[i]]", "matrices[b2[i]]").replace("out[usedBones[i]]", "out[b3[i]]"))),
})

REPL.update({
    "idx_s32": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[usedBones[(s32)i]]").replace("out[usedBones[i]]", "out[*(usedBones + i)]"))),
    "idx_types": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[usedBones[(s32)i]]").replace("out[usedBones[i]]", "out[usedBones[(int)i]]"))),
    "idx_ptrsum": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[*(i + usedBones)]").replace("out[usedBones[i]]", "out[*(const u8 *)((u32)usedBones + i)]"))),
})

REPL.update({
    "cast_nc": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[((u8 *)usedBones)[i]]").replace("out[usedBones[i]]", "out[*(const u8 *)((u32)usedBones + i)]"))),
    "cast_s32": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[*(const u8 *)((s32)usedBones + i)]").replace("out[usedBones[i]]", "out[*(const u8 *)((u32)usedBones + i)]"))),
    "cast_u32_2": v((L0, L0.replace("matrices[usedBones[i]]", "matrices[*(const u8 *)((u32)usedBones + i)]").replace("out[usedBones[i]]", "out[*(const u8 *)((u32)usedBones + i)]"))),
    "cast_u32_1": v((L0, L0.replace("nodeInfo[usedBones[i]]", "nodeInfo[*(const u8 *)((u32)usedBones + i)]").replace("out[usedBones[i]]", "out[*(const u8 *)((s32)usedBones + i)]"))),
})

BC = REPL["blockcopy"][0][1]
PP = ("#pragma opt_propagation off\n", "#pragma opt_propagation reset\n")
REPL.update({
    "prop_off": v(pre=PP[0], post=PP[1]),
    "blockcopy_prop": [(FN, PP[0] + BC + PP[1])],
    "inl_prop": [(FN, PP[0] + REPL["inl_bone"][0][1] + PP[1])],
})

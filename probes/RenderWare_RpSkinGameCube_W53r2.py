"""Wave 53 (R2): fn_8044D344's first bone loop: three induction pointers over the used-bone list
(retail: mr r25,r31 / mr r27,r31 ahead of the loop) and the flag's zero formed in the loop."""
import os
SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
_a = _src.index("void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {")
FN = _src[_a:_src.index("\n}\n", _a) + 3]
def v(*pairs, pre="", post=""):
    fn = FN
    for a, b in pairs:
        assert a in fn, a
        fn = fn.replace(a, b, 1)
    return [(FN, pre + fn + post)]
L0 = """            for (i = 0; i < numUsedBones; i++) {
                boneToWorld.flags = 0;
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                fn_8047EBB8(&boneToWorld, &matrices[usedBones[i]], boneLTM);
                fn_8047EBB8(&out[usedBones[i]], &boneToWorld, last);
            }
"""
def L(body, pre=""):
    return v((L0, body), pre=pre)
INLM = "static inline void SkinBoneMatrix(R2Matrix *m, const R2Matrix *a, const R2Matrix *b) {\n    m->flags = 0;\n    fn_8047EBB8(m, a, b);\n}\n\n"
REPL = {
 "cur": [],
 # the three reads through pointers walked explicitly
 "walk3": L("""            {
                const u8 *b1 = usedBones;
                const u8 *b2 = usedBones;
                const u8 *b3 = usedBones;
                for (i = 0; i < numUsedBones; i++) {
                    boneToWorld.flags = 0;
                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[*b1].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[*b2], boneLTM);
                    fn_8047EBB8(&out[*b3], &boneToWorld, last);
                    b3++;
                    b2++;
                    b1++;
                }
            }
"""),
 "walk3b": L("""            {
                const u8 *b2 = usedBones;
                const u8 *b3 = usedBones;
                for (i = 0; i < numUsedBones; i++) {
                    boneToWorld.flags = 0;
                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[*b2], boneLTM);
                    fn_8047EBB8(&out[*b3], &boneToWorld, last);
                    b3++;
                    b2++;
                }
            }
"""),
 "inlm": L("""            for (i = 0; i < numUsedBones; i++) {
                boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                SkinBoneMatrix(&boneToWorld, &matrices[usedBones[i]], boneLTM);
                fn_8047EBB8(&out[usedBones[i]], &boneToWorld, last);
            }
""", pre=INLM),
}
W = """            {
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
REPL = {"w_u": L(W),
        "w_u32": L(W.replace("b3 = usedBones;\n", "b3 = usedBones;\n").replace("const u8 *b2 = usedBones;\n                const u8 *b3 = usedBones;\n", "const u8 *b3 = usedBones;\n                const u8 *b2 = usedBones;\n")),
}

"""Wave 53 (R2): fn_8044D344 (three walked used-bone pointers, w_u), declaration orders."""
import os, itertools
SCORE = ["fn_8044D344"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RpSkinGameCube.c"),
            encoding="utf-8", newline="").read().replace("\r\n", "\n")
D0 = """            R2Matrix inverse;
            R2Matrix boneToWorld;
            const R2Matrix *last;
            const u8 *usedBones;
            u32 i;
            const R2Matrix *matrices;
            u32 numUsedBones;
            const R2Matrix *boneLTM;
"""
B0 = """            {
                const u8 *b2 = usedBones;
                const u8 *b3 = usedBones;
"""
B1 = """            b2 = usedBones;
            b3 = usedBones;
            {
"""
assert D0 in _src and B0 in _src
DL = {"n": "            u32 numUsedBones;\n", "m": "            const R2Matrix *matrices;\n", "u": "            const u8 *usedBones;\n",
      "i": "            u32 i;\n", "l": "            const R2Matrix *last;\n", "2": "            const u8 *b2;\n", "3": "            const u8 *b3;\n",
      "t": "            const R2Matrix *boneLTM;\n"}
def V(order):
    d = "            R2Matrix inverse;\n            R2Matrix boneToWorld;\n" + "".join(DL[c] for c in order)
    return [(D0, d), (B0, B1)]
REPL = {}
for o in ("nmuil23t", "tnmuil23", "nmtuil23", "nmui23lt", "nm23uilt", "lui23nmt", "nmiul23t", "nmuil32t"):
    REPL["o_" + o] = V(o)
LW = """                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[*usedBones].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[*b2], boneLTM);
                    fn_8047EBB8(&out[*b3], &boneToWorld, last);
                    b3++;
                    b2++;
                    usedBones++;
"""
LI = """                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[b2[i]], boneLTM);
                    fn_8047EBB8(&out[b3[i]], &boneToWorld, last);
"""
assert LW in _src
REPL = {"idx": [(LW, LI)], "idx_d": [(LW, LI)] + V("nmuil23t")}
PP = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {"
for p in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_loop_invariants"):
    REPL["idx_" + p] = [(LW, LI), (PP, "#pragma %s off\n" % p + PP)]
INL = "static inline u32 SkinUsedBone(const u8 *bones, u32 i) {\n    return bones[i];\n}\n\n"
INLP = "static inline const u8 *SkinBone(const u8 *bones, u32 i) {\n    return &bones[i];\n}\n\n"
def LV(a, b, c, inl=INL):
    body = """                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[%s].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[%s], boneLTM);
                    fn_8047EBB8(&out[%s], &boneToWorld, last);
""" % (a, b, c)
    return [(LW, body), (PP, inl + PP)]
U = "usedBones[i]"; S = "SkinUsedBone(usedBones, i)"; P = "*SkinBone(usedBones, i)"
REPL = {"i_uss": LV(U, S, S), "i_sss": LV(S, S, S), "i_ssu": LV(S, S, U), "i_sus": LV(S, U, S),
        "p_upp": LV(U, P, P, INLP), "p_ppp": LV(P, P, P, INLP)}
F0 = "                for (i = 0; i < numUsedBones; i++) {\n"
INC = "                    b3++;\n                    b2++;\n                    usedBones++;\n"
assert F0 in _src and INC in _src
REPL = {"for4": [(F0, "                for (i = 0; i < numUsedBones; i++, b3++, b2++, usedBones++) {\n"), (INC, "")],
        "inc_first": [(F0, "                for (i = 0; i < numUsedBones;) {\n"), (INC, "                    i++;\n" + INC)],
}
for o in ("nmuil23t", "lui23nmt", "nmui23lt", "ui32lnmt", "l32uinmt"):
    REPL["for4_" + o] = REPL["for4"] + V(o)
D3 = D0.replace("            u32 i;\n", "            u32 i;\n            u32 j;\n            u32 k;\n")
def C3(loop, decl=D3):
    return [(D0, decl), (B0, "            {\n"), (F0, loop), (LW, """                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[usedBones[i]].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[usedBones[j]], boneLTM);
                    fn_8047EBB8(&out[usedBones[k]], &boneToWorld, last);
""")]
REPL = {"c3": C3("                for (i = 0, j = 0, k = 0; i < numUsedBones; i++, j++, k++) {\n"),
        "c3b": C3("                for (k = 0, j = 0, i = 0; i < numUsedBones; i++, j++, k++) {\n"),
        "c3c": C3("                for (i = 0, j = 0, k = 0; i < numUsedBones; k++, j++, i++) {\n"),
        "c3d": C3("                for (i = j = k = 0; i < numUsedBones; i++, j++, k++) {\n"),
}
def C3b(loop, a, b, c, decl=D3, init="            {\n", pre=""):
    r = [(D0, decl), (B0, init), (F0, loop), (LW, """                    boneLTM = RwFrameGetLTM(hierarchy->nodeInfo[%s].frame);
                    fn_8047EBB8(&boneToWorld, &matrices[%s], boneLTM);
                    fn_8047EBB8(&out[%s], &boneToWorld, last);
""" % (a, b, c))]
    if pre:
        r.append((PP, pre + PP))
    return r
LP = "                for (i = 0, j = 0, k = 0; i < numUsedBones; i++, j++, k++) {\n"
LP1 = "                for (i = 0; i < numUsedBones; i++) {\n"
CP = "            {\n                const u8 *b2 = usedBones;\n                const u8 *b3 = usedBones;\n"
NP = "#pragma opt_propagation off\n"
REPL = {
 "c3cp": C3b(LP, "usedBones[i]", "b2[j]", "b3[k]", init=CP),
 "c3cp_np": C3b(LP, "usedBones[i]", "b2[j]", "b3[k]", init=CP, pre=NP),
 "c1cp_np": C3b(LP1, "usedBones[i]", "b2[i]", "b3[i]", init=CP, pre=NP),
 "c3_np": C3b(LP, "usedBones[i]", "usedBones[j]", "usedBones[k]", pre=NP),
 "c3_ijk2": C3b(LP, "usedBones[k]", "usedBones[j]", "usedBones[i]"),
}
LPs = "                for (i = 0, j = 0, k = 0; i < skin->numUsedBones; i++, j++, k++) {\n"
def C3s(loop, a, b, c, pre=""):
    r = C3b(loop, a, b, c, pre=pre)
    r = [(x, y.replace("            matrices = skin->matrices;\n", "").replace("            numUsedBones = skin->numUsedBones;\n", "")) if x == D0 else (x, y) for x, y in r]
    return r
_M = "            usedBones = skin->usedBones;\n            matrices = skin->matrices;\n            numUsedBones = skin->numUsedBones;\n"
assert _M in _src
REPL = {
 "s_mn": C3b(LPs, "usedBones[i]", "skin->matrices[usedBones[j]]", "usedBones[k]") + [(_M, "            usedBones = skin->usedBones;\n")],
 "s_n": C3b(LPs, "usedBones[i]", "matrices[usedBones[j]]", "usedBones[k]") + [(_M, "            usedBones = skin->usedBones;\n            matrices = skin->matrices;\n")],
}
for kk in list(REPL):
    REPL[kk] = [(a, b.replace("&matrices[skin->matrices[usedBones[j]]]", "&skin->matrices[usedBones[j]]")) for a, b in REPL[kk]]
SIG0 = "void fn_8044D344(R2Matrix *out, R2Skin *skin, R2Matrix *ltm, R2HAnimHierarchy *hierarchy) {\n"
F4 = REPL_F4 = [(F0, "                for (i = 0; i < numUsedBones; i++, b3++, b2++, usedBones++) {\n"), (INC, "")]
def TOP(top, blk):
    d = "            R2Matrix inverse;\n            R2Matrix boneToWorld;\n" + "".join(DL[c] for c in blk)
    t = "".join(DL[c].replace("            ", "    ") for c in top)
    return F4 + [(D0, d), (B0, B1), (SIG0, SIG0 + t)]
REPL = {"top_mn": TOP("mn", "uil23t"), "top_nm": TOP("nm", "uil23t"), "top_mn23": TOP("mn23", "uilt"), "top_23mn": TOP("23mn", "uilt"),
        "top_mn_lui": TOP("mn", "lui23t"), "top_all": TOP("mn23uil", "t")}

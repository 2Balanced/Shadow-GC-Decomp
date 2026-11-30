"""Wave 43: fn_80038D24 - int against s32 (long) for the search id, the node ids, the node count,
the counter and the parameter."""
import itertools
SCORE = ["fn_80038D24", "fn_80038DD8", "fn_80038780"]
_src = open("src/Game/UnkClumpFade_80038120.cpp", encoding="utf-8").read()
MID = "struct UnkNodeSearch_80038D24 {\n    /* 0x0 */ s32 m_id;\n"
NID = "    /* 0x0 */ s32 nodeID;\n"
NN = "    /* 0x04 */ s32 numNodes;\n"
PID = 'extern "C" RwFrame *fn_80038D24(RpClump *clump, s32 id) {\n'
LOOPI = "        for (int i = 0; i < hierarchy->numNodes; i++) {\n            nodeFrame = hierarchy->pNodeInfo[i].pFrame;\n            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {\n"
for a in (MID, NID, NN, PID, LOOPI):
    assert _src.count(a) == 1, a
REPL = {}
for mt, nt, ct, pt, it in itertools.product(("s32", "int"), ("s32", "int"), ("s32", "int"), ("s32", "int"), ("int", "s32")):
    REPL["m%s_n%s_c%s_p%s_i%s" % (mt, nt, ct, pt, it)] = [
        (MID, MID.replace("s32 m_id", mt + " m_id")), (NID, NID.replace("s32 nodeID", nt + " nodeID")),
        (NN, NN.replace("s32 numNodes", ct + " numNodes")), (PID, PID.replace("s32 id", pt + " id")),
        (LOOPI, LOOPI.replace("for (int i", "for (" + it + " i"))]
SCRN = "extern s32 lbl_805F0170;\n"
assert _src.count(SCRN) == 1
REPL2 = {}
REPL2["scr_int"] = [(SCRN, "extern int lbl_805F0170;\n")]
REPL2["scr_u32"] = [(SCRN, "extern u32 lbl_805F0170;\n")]
REPL2["scr_const"] = [(SCRN, "extern const s32 lbl_805F0170;\n")]
REPL2["scr_int_local"] = [(SCRN, "extern int lbl_805F0170;\n"), ("    color.alpha = color.alpha * alpha[lbl_805F0170] + 0.5f;\n", "    int screen = lbl_805F0170;\n    color.alpha = color.alpha * alpha[screen] + 0.5f;\n")]
REPL.update(REPL2)

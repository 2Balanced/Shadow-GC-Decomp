"""Wave 51 (M1): which of this wave's changes renumber the unit's @N constants (orig = start of wave)."""
CUR = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
ORIG = open("build/t/MotionPlayWork.orig.cpp", encoding="utf-8").read()
# st12 on orig
P1 = "fn_8040C148(&s_matrices[index], fn_80411700(lbl_805F13A8));\n                    s_rootSet[index] = 1;\n                }\n                continue;"
P2 = "                fn_8040C148(&matrix, fn_80411700(lbl_805F13A8));\n                src = &matrix;"
def st12(t):
    return t.replace(P1, P1.replace("fn_80411700(lbl_805F13A8)", "StackTop()"), 1).replace(P2, P2.replace("fn_80411700(lbl_805F13A8)", "StackTop()"), 1)
s = CUR.index('extern "C" void fn_804175C8(MotionPlayWork *work) {'); e = CUR.index(chr(10) + "}" + chr(10), s) + 3
s0 = ORIG.index('extern "C" void fn_804175C8(MotionPlayWork *work) {'); e0 = ORIG.index(chr(10) + "}" + chr(10), s0) + 3
F75 = CUR[s:e]
REPL = {
    "orig": [(CUR, ORIG)],
    "o_st12": [(CUR, st12(ORIG))],
    "o_75": [(CUR, ORIG[:s0] + F75 + ORIG[e0:])],
    "o_75sall": [(CUR, ORIG[:s0] + ORIG[s0:e0].replace("fn_80411700(lbl_805F13A8)", "StackTop()") + ORIG[e0:])],
}
SCORE = ["fn_804175C8"]
O75 = ORIG[s0:e0]
def o(f): return [(CUR, ORIG[:s0] + f + ORIG[e0:])]
REPL["o_st1"] = o(O75.replace("fn_80411700(lbl_805F13A8)", "StackTop()", 1))
REPL["o_top"] = o(O75.replace("            top = TopMatrix();\n            fn_8040B59C(top, &offset);", "            fn_8040B59C(TopMatrix(), &offset);", 1))
REPL["o_tm1"] = o(O75.replace("fn_8040B6F8(TopMatrix());", "fn_8040B6F8(&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]);", 1))
REPL["o_nidx"] = o(F75.replace("StackTop()", "fn_80411700(lbl_805F13A8)"))
def fn(t, name):
    a = t.index('extern "C" void %s(' % name); b = t.index(chr(10) + "}" + chr(10), a) + 3
    return a, b
a, b = fn(CUR, "fn_8041DBD4"); a0, b0 = fn(ORIG, "fn_8041DBD4")
UD = "inline void UnitM(Mtx34f *m) {\n    fn_8040B6F8(m ? m : &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]);\n}\n\n"
REPL = {"o_dbd4": [(CUR, ORIG[:a0].replace("/* Blended rotation channel: blends the Euler", UD + "/* Blended rotation channel: blends the Euler") + CUR[a:b] + ORIG[b0:])],
        "orig": [(CUR, ORIG)]}
D = CUR[a:b]
REPL["d_unit"] = [(CUR, ORIG[:a0].replace("/* Blended rotation channel: blends the Euler", UD + "/* Blended rotation channel: blends the Euler") + D.replace("StackTop()", "fn_80411700(lbl_805F13A8)") + ORIG[b0:])]
REPL["d_st"] = [(CUR, ORIG[:a0] + D.replace("UnitM(0);", "fn_8040B6F8(TopMatrix());") + ORIG[b0:])]

SIG = "void fn_8040780C(MwPly *ply) {"
CLR = """static inline void mwsfsvr_ClrBusy(MwPly *ply) {
    MwsfdWork *work = fn_80406EB0();
    if (ply != NULL) {
        ply->busy = 0;
    }
    work->busy = 0;
}

static inline void mwsfsvr_SetBusy1(MwPly *ply) {
    MwsfdWork *work = fn_80406EB0();
    if (ply != NULL) {
        ply->busy = 1;
    }
    work->busy = 1;
}

"""
L0 = "            mwsfsvr_SetBusy(ply, 0);\n"
L1 = "            mwsfsvr_SetBusy(ply, 1);\n"
REPL = {}
REPL["a"] = [(SIG, CLR + SIG), (L0, "            mwsfsvr_ClrBusy(ply);\n")]
REPL["b"] = [(SIG, CLR + SIG), (L0, "            mwsfsvr_ClrBusy(ply);\n"), ("    mwsfsvr_SetBusy(ply, 0);\n    fn_80403054", "    mwsfsvr_ClrBusy(ply);\n    fn_80403054")]
REPL["c"] = [(SIG, CLR + SIG), (L0, "            mwsfsvr_ClrBusy(ply);\n"), (L1, "            mwsfsvr_SetBusy1(ply);\n")]
REPL["d"] = [(SIG, CLR + SIG), (L1, "            mwsfsvr_SetBusy1(ply);\n")]
SCORE = ["fn_8040780C"]
MAC = """#define MWSFSVR_SET_BUSY(ply, b) do { MwsfdWork *w_ = fn_80406EB0(); if ((ply) != NULL) { (ply)->busy = (b); } w_->busy = (b); } while (0)

"""
REPL["m1"] = [(SIG, MAC + SIG), (L0, "            MWSFSVR_SET_BUSY(ply, 0);\n"), (L1, "            MWSFSVR_SET_BUSY(ply, 1);\n")]
REPL["m2"] = [(SIG, MAC + SIG), (L0, "            MWSFSVR_SET_BUSY(ply, 0);\n"), (L1, "            MWSFSVR_SET_BUSY(ply, 1);\n"),
   ("    mwsfsvr_SetBusy(ply, 1);\n    fn_804030D4();\n    mwsfsvr_SetBusy(ply, 0);\n", "    MWSFSVR_SET_BUSY(ply, 1);\n    fn_804030D4();\n    MWSFSVR_SET_BUSY(ply, 0);\n")]
REPL["m3"] = [(SIG, MAC + SIG), (L0, "            MWSFSVR_SET_BUSY(ply, 0);\n")]
REPL["w1"] = [(L0, "            {\n                MwsfdWork *work = fn_80406EB0();\n                if (ply != NULL) {\n                    ply->busy = 0;\n                }\n                work->busy = 0;\n            }\n"), (L1, "            {\n                MwsfdWork *work = fn_80406EB0();\n                if (ply != NULL) {\n                    ply->busy = 1;\n                }\n                work->busy = 1;\n            }\n")]
TWO = """static inline void mwsfsvr_PlyBusy(MwPly *ply, Sint32 busy) {
    if (ply != NULL) {
        ply->busy = busy;
    }
}

static inline void mwsfsvr_WorkBusy(MwsfdWork *work, Sint32 busy) {
    work->busy = busy;
}

"""
E0 = "            {\n                MwsfdWork *work = fn_80406EB0();\n                mwsfsvr_PlyBusy(ply, 0);\n                mwsfsvr_WorkBusy(work, 0);\n            }\n"
E1 = "            {\n                MwsfdWork *work = fn_80406EB0();\n                mwsfsvr_PlyBusy(ply, 1);\n                mwsfsvr_WorkBusy(work, 1);\n            }\n"
REPL["t1"] = [(SIG, TWO + SIG), (L0, E0)]
REPL["t2"] = [(SIG, TWO + SIG), (L0, E0), (L1, E1)]
E0b = "            {\n                MwsfdWork *work = fn_80406EB0();\n                mwsfsvr_PlyBusy(ply, 0);\n                work->busy = 0;\n            }\n"
REPL["t3"] = [(SIG, TWO + SIG), (L0, E0b)]
REPL["i0"] = [(L0, "            mwsfsvr_SetBusy(ply, i - i);\n")]
def clr(a, b):
    return [(SIG, ("static inline void mwsfsvr_ClrBusyT(MwPly *ply) {\n    MwsfdWork *work = fn_80406EB0();\n    if (ply != NULL) {\n        ply->busy = %s;\n    }\n    work->busy = %s;\n}\n\n" % (a, b)) + SIG), (L0, "            mwsfsvr_ClrBusyT(ply);\n")]
REPL["u1"] = clr("0", "0U")
REPL["u2"] = clr("0U", "0")
REPL["u3"] = clr("0", "(Sint32)NULL")
REPL["u4"] = clr("0L", "0")
REPL["u5"] = clr("0", "0L")
REPL["u6"] = clr("(Sint16)0", "0")
REPL["u7"] = clr("0", "(Sint8)0")
REPL["u8"] = [(L0, "            mwsfsvr_SetBusy(ply, 0U);\n")]
REPL["u9"] = [(L0, "            mwsfsvr_SetBusy(ply, 0L);\n")]

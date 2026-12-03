SIG = "void fn_8040780C(MwPly *ply) {"
OLD = """    if (ply->inSvr == 1) {
        for (i = 0; i < 10; i++) {
            mwsfsvr_SetBusy(ply, 1);
            fn_803C46E0();
            mwsfsvr_SetBusy(ply, 0);
            if (ply->inSvr != 1) {
                break;
            }
        }
    }
"""
LOOPINL = """static inline void mwsfsvr_Loop(MwPly *ply) {
    Sint32 i;
    for (i = 0; i < 10; i++) {
        mwsfsvr_SetBusy(ply, 1);
        fn_803C46E0();
        mwsfsvr_SetBusy(ply, 0);
        if (ply->inSvr != 1) {
            break;
        }
    }
}

"""
REPL = {
 "ret": [(OLD, """    if (ply->inSvr != 1) {
        return;
    }
    for (i = 0; i < 10; i++) {
        mwsfsvr_SetBusy(ply, 1);
        fn_803C46E0();
        mwsfsvr_SetBusy(ply, 0);
        if (ply->inSvr != 1) {
            break;
        }
    }
""")],
 "blk": [("void fn_8040780C(MwPly *ply) {\n    Sint32 i;\n", "void fn_8040780C(MwPly *ply) {\n"), (OLD, OLD.replace("    if (ply->inSvr == 1) {\n", "    if (ply->inSvr == 1) {\n        Sint32 i;\n"))],
 "inl": [(SIG, LOOPINL + SIG), (OLD, "    if (ply->inSvr == 1) {\n        mwsfsvr_Loop(ply);\n    }\n")],
 "inl2": [(SIG, LOOPINL.replace("    Sint32 i;\n    for", "    Sint32 i;\n    if (ply->inSvr != 1) {\n        return;\n    }\n    for") + SIG), (OLD, "    mwsfsvr_Loop(ply);\n")],
 "whl": [(OLD, """    if (ply->inSvr == 1) {
        i = 0;
        do {
            mwsfsvr_SetBusy(ply, 1);
            fn_803C46E0();
            mwsfsvr_SetBusy(ply, 0);
        } while (ply->inSvr == 1 && ++i < 10);
    }
""")],
 "cnt": [(OLD, """    for (i = 0; ply->inSvr == 1 && i < 10; i++) {
        mwsfsvr_SetBusy(ply, 1);
        fn_803C46E0();
        mwsfsvr_SetBusy(ply, 0);
    }
""")],
}
for k in list(REPL):
    pass
SCORE = ["fn_8040780C"]

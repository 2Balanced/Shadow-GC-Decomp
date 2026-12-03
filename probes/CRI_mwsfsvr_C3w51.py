SIG = "void fn_8040780C(MwPly *ply) {"
END = "void fn_804078D8(MwPly *ply, Sint32 busy) {"
CLR = """static inline void mwsfsvr_ClrBusy(MwPly *ply) {
    MwsfdWork *work = fn_80406EB0();
    if (ply != NULL) {
        ply->busy = 0;
    }
    work->busy = 0;
}

"""
L0 = "            mwsfsvr_SetBusy(ply, 0);\n"
REPL = {}
for p in ["opt_propagation", "opt_common_subs", "opt_loop_invariants", "opt_lifetimes", "opt_dead_assignments"]:
    REPL["clr_" + p] = [(SIG, CLR + "#pragma %s off\n" % p + SIG), (END, "#pragma %s reset\n" % p + END), (L0, "            mwsfsvr_ClrBusy(ply);\n")]
    REPL["org_" + p] = [(SIG, "#pragma %s off\n" % p + SIG), (END, "#pragma %s reset\n" % p + END)]
REPL["clr_cs_prop"] = [(SIG, CLR + "#pragma opt_common_subs off\n#pragma opt_propagation off\n" + SIG), (END, "#pragma opt_common_subs reset\n#pragma opt_propagation reset\n" + END), (L0, "            mwsfsvr_ClrBusy(ply);\n")]
REPL["zl"] = [(L0, "            {\n                MwsfdWork *work = fn_80406EB0();\n                if (ply != NULL) {\n                    ply->busy = i - i;\n                }\n                work->busy = i - i;\n            }\n")]
REPL["opt1"] = [(SIG, "#pragma optimization_level 1\n" + SIG), (END, "#pragma optimization_level reset\n" + END)]
REPL["opt2"] = [(SIG, "#pragma optimization_level 2\n" + SIG), (END, "#pragma optimization_level reset\n" + END)]
REPL["opt3"] = [(SIG, "#pragma optimization_level 3\n" + SIG), (END, "#pragma optimization_level reset\n" + END)]
SCORE = ["fn_8040780C"]

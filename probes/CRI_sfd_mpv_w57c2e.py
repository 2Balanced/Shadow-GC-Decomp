SCORE = ["fn_803F4084", "fn_803F83FC"]
exec(open("probes/CRI_sfd_mpv_w57c2c.py").read().split("REPL =")[0])
INL = "static inline s32 SfdMpvSetBuf(SfdMpvHn *hn, u8 *buf, s32 count, s32 size) {"
I1 = "static inline s32 SfdMpvFrmLess("
F0 = "s32 fn_803F4084(SfdMpvHn *hn) {"
CALL = "        SfdMpvSetBuf(hn, lbl_805CB5F4, lbl_805CB5F0, lbl_805CB5EC);"
FE = CALL + "\n    }\n    return 0;\n}\n"
REPL = {}
for pr in ["opt_lifetimes off", "opt_propagation off", "opt_dead_assignments off", "opt_loop_invariants off", "opt_common_subs off"]:
    k = pr.split()[0][4:8]
    REPL["Ai_" + k] = [(O, A), (INL, "#pragma push\n#pragma " + pr + "\n" + INL), (I1, "#pragma pop\n" + I1)]
    REPL["Aif_" + k] = [(O, A), (INL, "#pragma push\n#pragma " + pr + "\n" + INL), (I1, "#pragma pop\n" + I1), (F0, "#pragma push\n#pragma " + pr + "\n" + F0), (FE, FE + "#pragma pop\n")]

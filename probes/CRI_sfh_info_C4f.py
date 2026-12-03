exec(open("probes/CRI_sfh_info_C4d.py").read())
REPL = {}
ASMB = """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    DECL
    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    BODY
    return 1;
}"""
A1 = """v = data->f_80;
    asm {
        rlwinm r, v, 8, 8, 15
        rlwimi r, v, 24, 0, 7
        rlwimi r, v, 24, 16, 23
        rlwimi r, v, 8, 24, 31
    }
    *out = r;"""
V("a_vr", ASMB.replace("DECL", "register u32 v;\n    register u32 r;\n").replace("BODY", A1))
V("a_rv", ASMB.replace("DECL", "register u32 r;\n    register u32 v;\n").replace("BODY", A1))
V("a_vr_nr", ASMB.replace("DECL", "u32 v;\n    u32 r;\n").replace("BODY", A1))
V("a_blk", ASMB.replace("DECL", "").replace("BODY", "{\n    register u32 v = data->f_80;\n    register u32 r;\n    " + A1.replace("v = data->f_80;\n", "") + "\n    }"))
V("a_out", ASMB.replace("DECL", "register u32 v;\n    register u32 r;\n").replace("BODY", A1.replace("    *out = r;", "    asm { stw r, 0(out) }")))

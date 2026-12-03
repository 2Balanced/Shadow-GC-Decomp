exec(open("probes/CRI_sfh_info_C4d.py").read())
REPL = {}
B = """s32 fn_804016A8(SfhInfo *sh, register s32 *out) {
    register SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    asm {
        lwz r6, 0x80(data)
        rlwinm r0, r6, 8, 8, 15
        rlwimi r0, r6, 24, 0, 7
        rlwimi r0, r6, 24, 16, 23
        rlwimi r0, r6, 8, 24, 31
        stw r0, 0(out)
    }
    return 1;
}"""
V("full", B)
V("full_pk", B)
REPL["full_pk"] = [(BODY, B)]
B2 = B.replace("""        lwz r6, 0x80(data)
""", "").replace("    asm {", "    v = data->f_80;\n    asm {").replace("register SfhData *data;", "register SfhData *data;\n    register u32 v;").replace("r6", "v")
V("half", B2)
REPL["half_pk"] = [(BODY, B2)]

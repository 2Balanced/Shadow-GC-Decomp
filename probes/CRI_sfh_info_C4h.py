exec(open("probes/CRI_sfh_info_C4d.py").read())
REPL = {}
B = """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    register SfhData *data;
    register u32 v;
    register u32 r;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    asm {
        lwz v, 0x80(data)
        rlwinm r, v, 8, 8, 15
        rlwimi r, v, 24, 0, 7
        rlwimi r, v, 24, 16, 23
        rlwimi r, v, 8, 24, 31
    }
    *out = r;
    return 1;
}"""
V("ld", B)
V("ld_rv", B.replace("    register u32 v;\n    register u32 r;\n", "    register u32 r;\n    register u32 v;\n"))
V("ld_d", B.replace("    register SfhData *data;\n    register u32 v;\n    register u32 r;\n", "    register u32 v;\n    register u32 r;\n    register SfhData *data;\n"))

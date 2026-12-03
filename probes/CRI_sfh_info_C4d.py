exec(open("probes/CRI_sfh_info_C4b.py").read())
SCORE = ["fn_804016A8"]
BODY = """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = SfhSwap32(data->f_80);
    return 1;
}"""
PRE = [("#define CRI_SFH_INLINES", "#pragma defer_codegen off\n#define CRI_SFH_INLINES"), (F, "#pragma peephole off\n" + F), (F2, F2 + "\n#pragma peephole reset\n")]
def V(name, body, sw=SWI):
    REPL[name] = [(SW, sw), (BODY, body)] + PRE[:1] + [("\n" + body.split("{")[0], "\n#pragma peephole off\n" + body.split("{")[0]), (body, body + "\n#pragma peephole reset\n")]
REPL = {}
V("base", BODY)
V("vre", """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    u32 v = 0;

    *out = v;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = data->f_80;
    *out = SfhSwap32(v);
    return 1;
}""")
V("vloc", """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    u32 v;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = data->f_80;
    *out = SfhSwap32(v);
    return 1;
}""")
V("vloc0", """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    u32 v;
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = data->f_80;
    *out = SfhSwap32(v);
    return 1;
}""")
SWM = """#define SFH_SWAP32(v) (__rlwimi(__rlwimi(__rlwimi(__rlwinm((v), 8, 8, 15), (v), 24, 0, 7), (v), 24, 16, 23), (v), 8, 24, 31))
static inline u32 SfhSwap32(u32 v) {
    return SFH_SWAP32(v);
}"""
V("nest", BODY, SWM)
V("nestloc", """s32 fn_804016A8(SfhInfo *sh, s32 *out) {
    SfhData *data;
    u32 v;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    v = data->f_80;
    *out = SFH_SWAP32(v);
    return 1;
}""", SWM)
V("nestdir", BODY.replace("SfhSwap32(data->f_80)", "SFH_SWAP32(data->f_80)"), SWM)

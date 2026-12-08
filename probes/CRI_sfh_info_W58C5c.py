"""sfh_info wave 58 (C5), on the current file (deferred, peephole on): the stwbrx rule needs the
chain's source unchanged up to the store; a dead carry-writing redefinition of the word between
the swap and the store (kept to allocation by opt_dead_assignments off, one web by opt_lifetimes
off) blocks it, and the post-allocation peephole deletes it."""
SCORE = ["fn_8040102C"]
OLD = """s32 fn_8040102C(SfhInfo *sh, s32 *out) {
    SfhData *data;

    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
    *out = SfhSwap32(data->f_C0);
    return 1;
}"""
SW2 = """static inline u32 SfhSwap32b(u32 v) {
    return (v << 24) | ((v << 8) & 0xFF0000) | ((v >> 8) & 0xFF00) | (v >> 24);
}

"""
PRE = "#pragma opt_lifetimes off\n#pragma opt_dead_assignments off\n"
POST = "\n#pragma opt_dead_assignments reset\n#pragma opt_lifetimes reset"
def fn(decl, tail, swap="SfhSwap32b", pre=PRE, post=POST):
    body = """s32 fn_8040102C(SfhInfo *sh, s32 *out) {
    SfhData *data;
%s
    *out = 0;
    data = SfhGetData(sh);
    if (!SfhReady(sh)) {
        return 0;
    }
%s
    return 1;
}""" % (decl, tail)
    return [(OLD, SW2 + pre + body + post)]
REPL = {}
REPL["a_sraw"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;")
REPL["a_div"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)w / 2;\n    *out = r;")
REPL["a_rw"] = fn("    u32 r;\n    u32 w;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;")
REPL["a_s32"] = fn("    s32 w;\n    s32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w >>= 1;\n    *out = r;")
REPL["a_old"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32(w);\n    w = (s32)w >> 1;\n    *out = r;")
REPL["b_wdata"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)data >> 1;\n    *out = r;")
REPL["b_both"] = fn("    u32 w;\n    u32 r;\n    s32 d;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    d = (s32)data >> 1;\n    *out = r;")
REPL["b_both2"] = fn("    u32 w;\n    u32 r;\n    s32 d;", "    w = data->f_C0;\n    d = (s32)data >> 1;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;")
REPL["b_both3"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    data = (SfhData *)((s32)data >> 1);\n    *out = r;")
REPL["b_both4"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    data = (SfhData *)((s32)data >> 1);\n    r = SfhSwap32b(w);\n    w = (s32)w >> 1;\n    *out = r;")
REPL["b_divd"] = fn("    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)data / 2;\n    *out = r;")
B_DECL, B_TAIL = "    u32 w;\n    u32 r;", "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (s32)data >> 1;\n    *out = r;"
REPL["c_nopr"] = fn(B_DECL, B_TAIL, pre="", post="")
REPL["c_lt"] = fn(B_DECL, B_TAIL, pre="#pragma opt_lifetimes off\n", post="\n#pragma opt_lifetimes reset")
REPL["c_da"] = fn(B_DECL, B_TAIL, pre="#pragma opt_dead_assignments off\n", post="\n#pragma opt_dead_assignments reset")
REPL["c_oldsw"] = fn(B_DECL, B_TAIL.replace("SfhSwap32b", "SfhSwap32"))
REPL["c_u"] = fn(B_DECL, "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (u32)data >> 1;\n    *out = r;")
REPL["c_copy"] = fn(B_DECL, "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (u32)data;\n    *out = r;")
REPL["c_add"] = fn(B_DECL, "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = (u32)data + 1;\n    *out = r;")
REPL["c_ld"] = fn(B_DECL, "    w = data->f_C0;\n    r = SfhSwap32b(w);\n    w = data->f_BC;\n    *out = r;")

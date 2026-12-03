"""sfh_info: peephole off file-wide plus intrinsic swap (wave 50, C4)."""
SCORE = ["fn_804016A8","fn_804014E0"]
SW = """static inline u32 SfhSwap32(u32 v) {
    return (v >> 24) | ((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000) | (v << 24);
}"""
SWI = """static inline u32 SfhSwap32(u32 v) {
    u32 r = __rlwinm(v, 8, 8, 15);
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}"""
END = """    *out = e->u.v.f_27;
    return 1;
}"""
REPL = {
 "base": [],
 "pk_end": [(SW, SWI), (END, END + "\n#pragma peephole off\n")],
 "pk_top": [(SW, SWI), ("#define CRI_SFH_INLINES", "#pragma peephole off\n#define CRI_SFH_INLINES")],
}
SCORE = [__import__("builtins").open("build/t/sfhfns.txt").read().strip().strip(",").replace('"','').split(",")][0]
F = "s32 fn_804016A8(SfhInfo *sh, s32 *out) {"
F2 = """    *out = SfhSwap32(data->f_80);
    return 1;
}"""
REPL["dc"] = [("#define CRI_SFH_INLINES", "#pragma defer_codegen off\n#define CRI_SFH_INLINES")]
REPL["dc_pk"] = [(SW, SWI), ("#define CRI_SFH_INLINES", "#pragma defer_codegen off\n#define CRI_SFH_INLINES"), (F, "#pragma peephole off\n" + F), (F2, F2 + "\n#pragma peephole reset\n")]

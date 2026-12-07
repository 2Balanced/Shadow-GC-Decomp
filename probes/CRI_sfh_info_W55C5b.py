"""sfh_info with `#pragma defer_codegen off`, the functions in address order, and the seven
32-bit readers under a per-function `#pragma peephole off` (wave 55, C5)."""
import re

OLD = open("src/CRI/sfh_info.c", encoding="utf-8").read().replace("\r\n", "\n")
START = OLD.index("s32 fn_804016A8(")
REGION = OLD[START:]
# split into function definitions (each ends with "\n}\n")
FUNCS = re.findall(r"(?:/\*.*?\*/\n)?s32 fn_[0-9A-F]+\(.*?\n}\n", REGION, re.S)
assert "".join(FUNCS).replace("\n", "") == REGION.replace("\n", ""), "split"
NAMES = [re.search(r"fn_[0-9A-F]+", f).group(0) for f in FUNCS]
SCORE = ["fn_8040102C", "fn_80400AD4"]
READERS = {"fn_8040102C", "fn_804010C8", "fn_80401164", "fn_80401200", "fn_804014E0",
           "fn_804016A8", "fn_80400AD4"}

SWI = """static inline u32 SfhSwap32(u32 v) {
    u32 r = __rlwinm(v, 8, 8, 15);
    r = __rlwimi(r, v, 24, 0, 7);
    r = __rlwimi(r, v, 24, 16, 23);
    r = __rlwimi(r, v, 8, 24, 31);
    return r;
}"""
SW = """static inline u32 SfhSwap32(u32 v) {
    return (v >> 24) | ((v >> 8) & 0xFF00) | ((v << 8) & 0xFF0000) | (v << 24);
}"""
assert SW in OLD
DC = [("#define CRI_SFH_INLINES", "#pragma defer_codegen off\n#define CRI_SFH_INLINES")]


def build(pk=True, swap=None, fix=None):
    out = []
    for f, n in reversed(list(zip(FUNCS, NAMES))):
        if fix and n in fix:
            f = fix[n](f)
        if pk and n in READERS:
            f = "#pragma peephole off\n" + f + "#pragma peephole reset\n"
        out.append(f)
    r = DC + [(REGION, "\n".join(out))]
    if swap:
        r.append((SW, swap))
    return r


REPL = {"base": []}
REPL["dc"] = build(pk=False)
REPL["dc_pk"] = build()
REPL["dc_pk_i"] = build(swap=SWI)

T = "    *out = SfhSwap32(data->f_C0);\n    return 1;\n"
EXPL = """    asm {
        lwz r6, 0xC0(data)
        rlwinm r0, r6, 8, 8, 15
        rlwimi r0, r6, 24, 0, 7
        rlwimi r0, r6, 24, 16, 23
        rlwimi r0, r6, 8, 24, 31
        stw r0, 0(out)
    }
    return 1;
"""
HD = "s32 fn_8040102C(SfhInfo *sh, s32 *out) {\n    SfhData *data;\n"
HDREG = "s32 fn_8040102C(SfhInfo *sh, register s32 *out) {\n    register SfhData *data;\n"
OWA = [("#define CRI_SFH_INLINES", "#pragma optimizewithasm off\n#define CRI_SFH_INLINES")]
fx = {"fn_8040102C": lambda f: f.replace(T, EXPL).replace(HD, HDREG)}
REPL["e_plain"] = [(T, EXPL), (HD, HDREG)]
REPL["e_owa"] = OWA + [(T, EXPL), (HD, HDREG)]
REPL["e_dcpk"] = build(fix=fx)
REPL["e_dcpk_owa"] = OWA + build(fix=fx)

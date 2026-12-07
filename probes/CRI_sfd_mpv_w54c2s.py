SCORE = ["fn_803F42F4"]
OLD = """        for (i = 0; i < lim; p++, i++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
"""
REPL = {
 "n2": [(OLD, OLD.replace("(i = 0; i < lim; p++, i++)", "(n2 = 0; n2 < lim; p++, n2++)").replace("- n1 + i;", "- n1 + n2;"))],
 "and": [(OLD, OLD.replace("fn_803D7224(p) & mask", "mask & fn_803D7224(p)"))],
 "n2and": [(OLD, OLD.replace("(i = 0; i < lim; p++, i++)", "(n2 = 0; n2 < lim; p++, n2++)").replace("- n1 + i;", "- n1 + n2;").replace("fn_803D7224(p) & mask", "mask & fn_803D7224(p)"))],
}
SO = """        skip = si.c1.len + si.c2.len - 3;
        skip = (skip > 0) ? skip : 0;
"""
REPL = {
 "s1": [(SO, "        n2 = si.c1.len + si.c2.len - 3;\n        skip = (n2 > 0) ? n2 : 0;\n")],
 "s2": [(SO, "        skip = si.c1.len + si.c2.len - 3;\n        skip = (skip < 0) ? 0 : skip;\n")],
 "s3": [(SO, "        lim = si.c1.len + si.c2.len - 3;\n        skip = (lim > 0) ? lim : 0;\n")],
 "s4": [(SO, "        i = si.c1.len + si.c2.len - 3;\n        skip = (i > 0) ? i : 0;\n")],
 "s5": [(SO, "        n1 = si.c1.len + si.c2.len - 3;\n        skip = (n1 > 0) ? n1 : 0;\n")],
}
_T = open("src/CRI/sfd_mpv.c").read()
_a = _T.index("s32 fn_803F42F4(SfdMpvHn *hn, void *sj, u32 mask) {")
_b = _T.index("\n}\n", _a) + 3
FO = _T[_a:_b]
R0 = dict(REPL)
R0["s0"] = []
REPL = {}
for k, v in R0.items():
    for pn, p in [("pr", "opt_propagation off"), ("ltpr", "opt_lifetimes off\n#pragma opt_propagation off"), ("lt", "opt_lifetimes off"), ("da", "opt_dead_assignments off"), ("cs", "opt_common_subs off")]:
        f = FO
        for o, n in v:
            f = f.replace(o, n)
        REPL[k + pn] = [(FO, "#pragma push\n#pragma " + p + "\n" + f + "#pragma pop\n")]

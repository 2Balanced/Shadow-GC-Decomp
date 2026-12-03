SCORE = ["fn_803EDED0"]
SIG = "void fn_803EDED0(SfdAdxHn *hn, u8 *buf, s32 len, s32 *out) {"
END = """        work->skip += i / (nch * 18) * 32;
    }
}
"""
REPL = {}
for pr in ("opt_lifetimes", "opt_propagation", "opt_common_subs", "opt_loop_invariants", "opt_dead_assignments", "opt_strength_reduction"):
    REPL["pg_" + pr] = [(SIG, "#pragma %s off\n" % pr + SIG), (END, END + "#pragma %s reset\n" % pr)]
REPL["lenp"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    for (i = 0; i < (len -= 18); i += 18) {")]
REPL["lenq"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    i = 0;\n    len -= 18;\n    for (; i < len; i += 18) {")]
REPL["lenr"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    len = len - 18;\n    for (i = 0; i < len; i += 18) {")]
B0 = """    u8 *p = buf;
    *out = 0;"""
L0 = "    len -= 18;\n    for (i = 0; i < len; i += 18) {\n        if (fn_803A8DA8(p, lbl_80518598, 18) != 0) {"
L1 = "    tbl = lbl_80518598;\n    len -= 18;\n    for (i = 0; i < len; i += 18) {\n        if (fn_803A8DA8(p, tbl, 18) != 0) {"
for pos in range(0, 7):
    decls = ["    SfdAdxWork *work = hn->work;\n", "    SfdAdxInfo *ai;\n", "    s32 i;\n", "    s32 nch;\n", "    s32 err;\n", "    u8 *p = buf;\n"]
    decls.insert(pos, "    const u8 *tbl;\n")
    REPL["tb%d" % pos] = [("".join(d for d in decls if "tbl" not in d), "".join(decls)), (L0, L1)]
REPL["inv1"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    for (i = 0; i < len - 18; i += 18) {")]
REPL["inv2"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    for (i = 0; i + 18 <= len; i += 18) {")]
REPL["inv3"] = [("    len -= 18;\n    for (i = 0; i < len; i += 18) {", "    i = 0;\n    while (i < (len - 18)) {"), ("        p += 18;\n    }\n    *out = i;", "        p += 18;\n        i += 18;\n    }\n    *out = i;")]

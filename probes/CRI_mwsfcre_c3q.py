exec(open("probes/CRI_mwsfcre_c3.py").read())
CR = NL
src = open("src/CRI/mwsfcre.c").read()
i = src.index("Sint32 fn_804066B8(MwsfdCrePrm *cprm) {")
j = src.index(CR + "}", i) + 3
fn_new = "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + base.replace(SUMOLD, sums["u3"]).replace(NL, CR) + "}"
fn_old = src[i:j]
prags = ["opt_common_subs", "opt_lifetimes", "opt_dead_assignments", "opt_loop_invariants", "opt_propagation", "opt_strength_reduction", "opt_dead_code", "opt_unroll_loops", "peephole", "global_optimizer"]
REPL = {}
for p in prags:
    REPL["P_" + p] = [(fn_old, "#pragma %s off" % p + CR + fn_new + CR + "#pragma %s reset" % p)]
REPL["P_O1"] = [(fn_old, "#pragma optimization_level 1" + CR + fn_new + CR + "#pragma optimization_level reset")]
REPL["P_O3"] = [(fn_old, "#pragma optimization_level 3" + CR + fn_new + CR + "#pragma optimization_level reset")]
REPL["P_none"] = [(fn_old, fn_new)]
BODIES = {}
SCORE = ["fn_804066B8"]
REPL = {}
v = {
 "k1": ("static const Sint32 mwsfcre_c20 = 0x20;" + NL + "static const Sint32 mwsfcre_c840 = 0x840;" + NL + "static const Sint32 mwsfcre_c4800 = 0x4800;" + NL,
        "    return w60 + (w5C + w58 + mwsfcre_c20 + w64 + mwsfcre_c840 + w54 + w50 + w48 + w4C + mwsfcre_c4800);"),
 "k2": ("", "    { Sint32 c20 = 0x20, c840 = 0x840, c4800 = 0x4800;" + NL + "    return w60 + (w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800); }"),
}
for k, (pre, s) in v.items():
    fn_k = "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + base.replace(SUMOLD, s) + "}"
    REPL[k] = [(fn_old, pre + fn_k)]
    REPL[k + "p"] = [(fn_old, pre + "#pragma opt_propagation off" + NL + fn_k + NL + "#pragma opt_propagation reset")]
REPL = {}
D = "    { Sint32 c20 = 0x20, c840 = 0x840, c4800 = 0x4800;" + NL
v = {
 "m1": D + "    return w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800 + w60; }",
 "m2": D + "    return w60 + w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800; }",
 "m3": D + "    size = w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800;" + NL + "    return w60 + size; }",
 "m4": D + "    return w60 + (w5C + w58 + c20 + w64 + (c840 + w54 + w50 + w48 + w4C + c4800)); }",
 "m5": "    { Sint32 c20 = 0x20, c40 = 0x40, c800 = 0x800, c4000 = 0x4000, c700 = 0x700, c100 = 0x100;" + NL + "    return w60 + (w5C + w58 + c20 + w64 + c40 + c800 + w54 + w50 + w48 + w4C + c4000 + c700 + c100); }",
 "m6": D + "    return w60 + ((w5C + w58) + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800); }",
 "m7": D + "    return (w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800) + w60; }",
}
for k, s in v.items():
    fn_k = "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + base.replace(SUMOLD, s) + "}"
    REPL[k] = [(fn_old, fn_k)]
REPL = {}
m2 = v["m2"]
for k, vv in orders.items():
    if k not in ("a", "d"): continue
    for fi, f in enumerate(firsts):
        b = HEAD % ("".join(f) + "".join("    Sint32 %s;" % x + NL for x in vv))
        fn_k = "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + b.replace(SUMOLD, m2) + "}"
        REPL["q%s%d" % (k, fi)] = [(fn_old, fn_k)]
        # constants declared at top
        b2 = HEAD % ("".join(f) + "".join("    Sint32 %s;" % x + NL for x in vv) + "    Sint32 c20 = 0x20, c840 = 0x840, c4800 = 0x4800;" + NL)
        fn_k = "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + b2.replace(SUMOLD, "    return w60 + w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800;") + "}"
        REPL["r%s%d" % (k, fi)] = [(fn_old, fn_k)]
REPL = {}
vv = orders["a"]
decl = "".join("    Sint32 %s;" % x + NL for x in vv)
SUMN = "    return w60 + w5C + w58 + c20 + w64 + c840 + w54 + w50 + w48 + w4C + c4800;"
CD = "    Sint32 c20 = 0x20, c840 = 0x840, c4800 = 0x4800;" + NL
def mk(top, body_repl=()):
    b = HEAD % (top + decl + CD)
    b = b.replace(SUMOLD, SUMN)
    for o, n in body_repl:
        b = b.replace(o, n)
    return [(fn_old, "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {" + b + "}")]
REPL["x1"] = mk("    Sint32 n = cprm->f14;" + NL + "    Sint32 ftype = cprm->ftype;" + NL, [("rate / 8", "cprm->f04 / 8")])
REPL["x2"] = mk("    Sint32 n = cprm->f14;" + NL + "    Sint32 rate = cprm->f04;" + NL, [("ftype ==", "cprm->ftype ==")])
REPL["x3"] = mk("    Sint32 n;" + NL + "    Sint32 ftype;" + NL + "    Sint32 rate;" + NL, [("    if (n <= 0) {", "    n = cprm->f14;" + NL + "    ftype = cprm->ftype;" + NL + "    rate = cprm->f04;" + NL + "    if (n <= 0) {")])
REPL["x4"] = mk("    Sint32 n;" + NL + "    Sint32 ftype;" + NL + "    Sint32 rate;" + NL, [("    if (n <= 0) {", "    ftype = cprm->ftype;" + NL + "    n = cprm->f14;" + NL + "    rate = cprm->f04;" + NL + "    if (n <= 0) {")])
REPL["x5"] = mk("    Sint32 ftype = cprm->ftype;" + NL + "    Sint32 rate = cprm->f04;" + NL + "    Sint32 n = cprm->f14;" + NL, [("    if (n <= 0) {" + NL + "        n = 1;" + NL + "    }", "    if (n <= 0) n = 1;")])
REPL["x6"] = mk("    Sint32 n = cprm->f14;" + NL + "    Sint32 ftype = cprm->ftype;" + NL + "    Sint32 rate = cprm->f04;" + NL, [("    if (n <= 0) {" + NL + "        n = 1;" + NL + "    }", "    n = (n <= 0) ? 1 : n;")])
REPL = {}
IFS = {"i0": None, "i1": "    if (n <= 0) n = 1;", "i2": "    n = (n <= 0) ? 1 : n;", "i3": "    if (n < 1) {" + NL + "        n = 1;" + NL + "    }", "i4": "    if (!(n > 0)) {" + NL + "        n = 1;" + NL + "    }"}
OLDIF = "    if (n <= 0) {" + NL + "        n = 1;" + NL + "    }"
for fi, f in enumerate(firsts):
    for ik, iv in IFS.items():
        REPL["y%d%s" % (fi, ik)] = mk("".join(f), [(OLDIF, iv)] if iv else [])
REPL = {}
import itertools as _it
for di, d in enumerate(_it.permutations(["n", "ftype", "rate"])):
    top = "".join("    Sint32 %s;" % x + NL for x in d)
    asg = "    n = cprm->f14;" + NL + "    ftype = cprm->ftype;" + NL + "    rate = cprm->f04;" + NL
    REPL["z%d" % di] = mk(top, [(OLDIF, asg + OLDIF)])

NL = chr(10)
OLD = "    n = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {"
REPL = {
 "len": [(OLD, "    len = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < len) {")],
 "k": [(OLD, "    k = fn_803B666C(sjd);" + NL + "    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < k) {")],
}
SCORE = ["fn_803B6C6C"]
F = "void fn_803B6C6C(AdxsjdObj *sjd) {"
base = dict(REPL)
REPL = {}
for k, v in list(base.items()) + [("n", [])]:
    for pr in ("opt_lifetimes", "opt_propagation", "opt_dead_assignments", "opt_common_subs"):
        REPL[k + "_" + pr] = v + [(F, "#pragma %s off\n" % pr + F)]

"""Wave 53 (C3): fn_803B6C6C under opt_lifetimes / opt_propagation off (function-scoped)."""
SCORE = ["fn_803B6C6C"]
A = "void fn_803B6C6C(AdxsjdObj *sjd) {\n"
B = "s32 fn_803B6F84(void *obj, s32 *nsmpl, s32 *nfree, s32 *ntrap) {"
def P(*names):
    on = "".join("#pragma %s off\n" % n for n in names)
    off = "".join("#pragma %s reset\n" % n for n in names)
    return [(A, on + A), (B, off + B)]
REPL = {
 "lo": P("opt_lifetimes"),
 "po": P("opt_propagation"),
 "lopo": P("opt_lifetimes", "opt_propagation"),
}
NN = [("    s16 hdrlen;\n    s32 n;\n", "    s16 hdrlen;\n"), ("    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n",
       "    len = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < len) {\n")]
NK = [("    s16 hdrlen;\n    s32 n;\n", "    s16 hdrlen;\n"), ("    n = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < n) {\n",
       "    k = fn_803B666C(sjd);\n    if (sjd->sjo[0]->vtbl->f24(sjd->sjo[0], 0) / 2 < k) {\n")]
REPL["nlen"] = NN
REPL["nlen_lo"] = NN + P("opt_lifetimes")
REPL["nk"] = NK
REPL["nlen_lopo"] = NN + P("opt_lifetimes", "opt_propagation")
REPL["nlen_po"] = NN + P("opt_propagation")
REPL["nk_lopo"] = NK + P("opt_lifetimes", "opt_propagation")

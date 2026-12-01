SYMBOLS = {}
BODIES = {}
OLD = "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n    if (pan == hn->pan[ch]) {\n        return;\n    }\n    hn->pan[ch] = pan;\n    fn_803CDB50();\n    if (hn->vc[ch] != 0) {\n        fn_8038A380(hn->vc[ch], axrna_pan_tbl[pan + 15]);\n    }\n"
def r(new):
    return [(OLD, new)]
REPL = {}
REPL["p_local"] = [(OLD, "    {\n    int p = MIN(pan, 15);\n    p = MAX(p, -15);\n    if (p == hn->pan[ch]) {\n        return;\n    }\n    hn->pan[ch] = p;\n    fn_803CDB50();\n    if (hn->vc[ch] != 0) {\n        fn_8038A380(hn->vc[ch], axrna_pan_tbl[p + 15]);\n    }\n    }\n")]
REPL["p_two"] = [(OLD, "    {\n    int p = MIN(pan, 15);\n    int q = MAX(p, -15);\n    if (q == hn->pan[ch]) {\n        return;\n    }\n    hn->pan[ch] = q;\n    fn_803CDB50();\n    if (hn->vc[ch] != 0) {\n        fn_8038A380(hn->vc[ch], axrna_pan_tbl[q + 15]);\n    }\n    }\n")]
REPL["p_tmp"] = [(OLD, OLD.replace("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    {\n    int t = MIN(pan, 15);\n    pan = MAX(t, -15);\n    }\n"))]
REPL["p_nest"] = [(OLD, OLD.replace("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = MAX((pan < 15 ? pan : 15), -15);\n"))]
REPL["p_if"] = [(OLD, OLD.replace("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    if (pan >= 15) {\n        pan = 15;\n    }\n    if (pan <= -15) {\n        pan = -15;\n    }\n"))]
SCORE = ["fn_803CDBA0", "fn_803CEA60"]
REPL2 = {}
CL = "static int axrna_clamp(int v, int lo, int hi) {\n    v = MIN(v, hi);\n    return MAX(v, lo);\n}\n\n/* Pan of one channel"
CL2 = "static int axrna_clamp(int v, int lo, int hi) {\n    v = MIN(v, hi);\n    v = MAX(v, lo);\n    return v;\n}\n\n/* Pan of one channel"
CL3 = "static int axrna_min(int a, int b) {\n    return a < b ? a : b;\n}\n\nstatic int axrna_max(int a, int b) {\n    return a > b ? a : b;\n}\n\n/* Pan of one channel"
REPL2["clamp1"] = [("/* Pan of one channel", CL), ("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = axrna_clamp(pan, -15, 15);\n")]
REPL2["clamp2"] = [("/* Pan of one channel", CL2), ("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = axrna_clamp(pan, -15, 15);\n")]
REPL2["minmax"] = [("/* Pan of one channel", CL3), ("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = axrna_min(pan, 15);\n    pan = axrna_max(pan, -15);\n")]
REPL2["minmax2"] = [("/* Pan of one channel", CL3), ("    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n", "    pan = axrna_max(axrna_min(pan, 15), -15);\n")]
REPL = REPL2
REPL = {}
for nm, prag in [("prop", "opt_propagation"), ("li", "opt_loop_invariants"), ("cse", "opt_common_subs"), ("da", "opt_dead_assignments"), ("dc", "opt_dead_code")]:
    REPL["cr_" + nm] = [("/* Create: one RNARES", "#pragma %s off\n/* Create: one RNARES" % prag), ("/* AX voice drop callback", "#pragma %s reset\n/* AX voice drop callback" % prag)]
REPL = {}
C = "    pan = MIN(pan, 15);\n    pan = MAX(pan, -15);\n"
forms = {
 "if1": "    if (pan > 15) {\n        pan = 15;\n    }\n    if (pan < -15) {\n        pan = -15;\n    }\n",
 "if2": "    if (pan >= 15) {\n        pan = 15;\n    }\n    if (pan <= -15) {\n        pan = -15;\n    }\n",
 "if3": "    if (pan > 15) {\n        pan = 15;\n    } else if (pan < -15) {\n        pan = -15;\n    }\n",
 "tern1": "    pan = (pan >= 15) ? 15 : pan;\n    pan = (pan <= -15) ? -15 : pan;\n",
 "tern2": "    pan = (pan > 15) ? 15 : pan;\n    pan = (pan < -15) ? -15 : pan;\n",
 "mm2": "    pan = MIN(15, pan);\n    pan = MAX(-15, pan);\n",
}
for k, v in forms.items():
    REPL[k] = [(C, v)]

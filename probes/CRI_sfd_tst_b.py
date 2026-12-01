SCORE = ["fn_803FEB30"]
A = """        adiff = diff;
        if (diff < 0) {
            adiff = -diff;
        }
"""
REPL = {}
V = {
"ie": """        if (diff < 0) {
            adiff = -diff;
        } else {
            adiff = diff;
        }
""",
"ie2": """        if (diff >= 0) {
            adiff = diff;
        } else {
            adiff = -diff;
        }
""",
"v10": """        adiff = diff;
        if (diff < 0) {
            adiff = -diff;
        }
""",
"ter": """        adiff = (diff < 0) ? -diff : diff;
""",
"ter2": """        adiff = (diff >= 0) ? diff : -diff;
""",
}
for k, v in V.items():
    REPL[k] = [(A, v)]
IE = V["ie"]
CMP = "        if (adiff > t->b * tst->p148.a / tst->p148.b) {"
REPL["ie_lim"] = [(A, IE), (CMP, "        lim = t->b * tst->p148.a / tst->p148.b;\n        if (adiff > lim) {")]
REPL["ie_lim2"] = [(A + CMP, "        lim = t->b * tst->p148.a / tst->p148.b;\n" + IE + "        if (adiff > lim) {")]
REPL["ie_rev"] = [(A, IE), (CMP, "        if (t->b * tst->p148.a / tst->p148.b < adiff) {")]
REPL["ie_u"] = [(A, IE.replace("adiff = -diff;", "adiff = 0 - diff;"))]
REPL["v1"] = [(A, """        adiff = diff;
        if (adiff < 0) {
            adiff = -adiff;
        }
""")]
REPL["v1b"] = [(A, """        if ((adiff = diff) < 0) {
            adiff = -diff;
        }
""")]
REPL["dd"] = [(A, """        adiff = diff;
        if (diff < 0) {
            adiff = -adiff;
        }
""")]
REPL["two"] = [(A, """        if (diff < 0) {
            adiff = diff;
            adiff = -adiff;
        } else {
            adiff = diff;
        }
""")]
REPL["two2"] = [(A, """        if (diff >= 0) {
            adiff = diff;
        } else {
            adiff = 0;
            adiff -= diff;
        }
""")]
REPL["neg"] = [(A, """        if (diff < 0) {
            adiff = -diff;
        } else {
            adiff = +diff;
        }
""")]
REPL["mul"] = [(A, """        if (diff < 0) {
            adiff = diff * -1;
        } else {
            adiff = diff;
        }
""")]
REPL["init"] = [(A, IE), ("    s64 adiff;\n", "    s64 adiff = 0;\n")]
REPL["blk"] = [(A + CMP, "        {\n            s64 a;\n\n            if (diff < 0) {\n                a = -diff;\n            } else {\n                a = diff;\n            }\n            adiff = a;\n        }\n" + CMP)]
REPL["twice"] = [(A, IE + "        adiff = adiff;\n")]
REPL["ptr"] = [(A, IE.replace("adiff = -diff;", "adiff = -diff;\n            (void)&adiff;"))]
REPL["ieP"] = [(A, IE), ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes off\n#pragma opt_propagation off\n"), ("#pragma opt_lifetimes reset\n", "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n")]
REPL["lbl"] = [(A, IE + "    lbl_x:\n")]
REPL["blk2"] = [(A, "        {\n" + IE + "        }\n")]
REPL["nestif"] = [(A + CMP, IE + "        if (tst->f_00C == 1)\n" + CMP)]
for pr in ("opt_common_subs", "opt_dead_code", "opt_strength_reduction", "opt_unroll_loops", "opt_dead_assignments"):
    REPL["ie_" + pr] = [(A, IE), ("#pragma opt_lifetimes off\n", "#pragma opt_lifetimes off\n#pragma %s off\n" % pr), ("#pragma opt_lifetimes reset\n", "#pragma opt_lifetimes reset\n#pragma %s reset\n" % pr)]
REPL["asg"] = [(A + CMP, IE + "        if (adiff > (lim = t->b * tst->p148.a / tst->p148.b)) {")]
OV = ("static inline s32 SfdTstAverage", "static inline s32 SfdTstOver(s64 v, SfdTstPair *t, SfdTstPair *p) {\n    return v > t->b * p->a / p->b;\n}\n\nstatic inline s32 SfdTstAverage")
REPL["over"] = [OV, (A + CMP, IE + "        if (SfdTstOver(adiff, t, &tst->p148)) {")]
REPL["over2"] = [OV, (A + CMP, "        if (SfdTstOver(diff < 0 ? -diff : diff, t, &tst->p148)) {")]
D0 = "        diff = t->a - now;\n" + A
REPL["cse1"] = [(D0, "        adiff = t->a - now;\n        if (adiff < 0) {\n            adiff = -adiff;\n        }\n"), ("hist[tst->f_014++ % tst->f_010] = diff;", "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["cse2"] = [(D0, "        if (t->a - now < 0) {\n            adiff = -(t->a - now);\n        } else {\n            adiff = t->a - now;\n        }\n"), ("hist[tst->f_014++ % tst->f_010] = diff;", "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["cse3"] = [(D0, "        diff = t->a - now;\n        if (diff < 0) {\n            adiff = -diff;\n        } else {\n            adiff = diff;\n        }\n"), ("hist[tst->f_014++ % tst->f_010] = diff;", "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["cse4"] = [(D0, "        diff = t->a - now;\n        if (t->a - now < 0) {\n            adiff = -(t->a - now);\n        } else {\n            adiff = t->a - now;\n        }\n")]
REPL["cse5"] = [(D0, "        diff = t->a - now;\n        if (diff < 0) {\n            adiff = -(t->a - now);\n        } else {\n            adiff = t->a - now;\n        }\n")]
REPL["cse6"] = [(D0, "        if (t->a - now < 0) {\n            adiff = -(t->a - now);\n        } else {\n            adiff = t->a - now;\n        }\n        diff = t->a - now;\n")]
REPL["cse7"] = [(D0, "        if (t->a - now < 0) {\n            adiff = now - t->a;\n        } else {\n            adiff = t->a - now;\n        }\n"), ("hist[tst->f_014++ % tst->f_010] = diff;", "hist[tst->f_014++ % tst->f_010] = t->a - now;")]
REPL["cse8"] = [(D0, "        if ((diff = t->a - now) < 0) {\n            adiff = -diff;\n        } else {\n            adiff = diff;\n        }\n")]
OV2 = ("static inline s32 SfdTstAverage", "static inline s32 SfdTstOver2(SfdTstPair *t, SfdTstPair *p, s64 v) {\n    return v > t->b * p->a / p->b;\n}\n\nstatic inline s64 SfdTstAbs(s64 v) {\n    if (v < 0) {\n        return -v;\n    }\n    return v;\n}\n\nstatic inline s32 SfdTstAverage")
REPL["ov3"] = [OV2, (D0 + CMP, "        diff = t->a - now;\n        if (SfdTstOver2(t, &tst->p148, diff < 0 ? -diff : diff)) {")]
REPL["ov4"] = [OV2, (D0 + CMP, "        diff = t->a - now;\n        if (SfdTstAbs(diff) > t->b * tst->p148.a / tst->p148.b) {")]
REPL["ov5"] = [OV2, (D0 + CMP, "        diff = t->a - now;\n        adiff = SfdTstAbs(diff);\n        if (adiff > t->b * tst->p148.a / tst->p148.b) {")]
REPL["ov6"] = [OV2, (D0 + CMP, "        diff = t->a - now;\n        if (SfdTstOver2(t, &tst->p148, SfdTstAbs(diff))) {")]
for k, mid in (("void0", "        (void)0;\n"), ("deadlim", "        lim = 0;\n"), ("semi", "        ;\n"), ("if0", "        if (0) {\n        }\n"), ("deadn", "        n = 0;\n"), ("selfasg", "        adiff = adiff;\n"), ("useme", "        (void)adiff;\n")):
    REPL["mid_" + k] = [(A + CMP, IE + mid + CMP)]
for k, mid in (("usen", "        n = adiff;\n"), ("usesec", "        sec = adiff;\n"), ("usehalf", "        half = adiff;\n")):
    REPL["mid_" + k] = [(A + CMP, IE + mid + CMP)]

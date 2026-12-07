SCORE = ["fn_803FC224"]
H0 = "s32 fn_803FC224(SfdHn *hn, s32 n, s32 v) {\n"
B0 = """            h = *pp;
            if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {
                h->flag[n] = v;
            }
"""
G = "static inline SfdHn *SfdCondHn(SfdHn **pp) {\n    SfdHn *q = *pp;\n    return q;\n}\n\n"
B = "static inline void SfdCondSet1(SfdHn **pp, s32 n, s32 v) {\n    SfdHn *h = *pp;\n    if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {\n        h->flag[n] = v;\n    }\n}\n\n"
REPL = {"base": []}
REPL["g"] = [(H0, G + H0), (B0, B0.replace("h = *pp;", "h = SfdCondHn(pp);"))]
REPL["b"] = [(H0, B + H0), (B0, "            SfdCondSet1(pp, n, v);\n"), ("    SfdHn **pp;\n    SfdHn *h;\n", "    SfdHn **pp;\n")]
B2 = "static inline void SfdCondSet1(SfdHn *h, s32 n, s32 v) {\n    if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {\n        h->flag[n] = v;\n    }\n}\n\n"
REPL["b2"] = [(H0, B2 + H0), (B0, "            SfdCondSet1(*pp, n, v);\n"), ("    SfdHn **pp;\n    SfdHn *h;\n", "    SfdHn **pp;\n")]
for k in ("b", "b2"):
    REPL[k + "o"] = REPL[k] + [("    s32 i;\n    SfdHn **pp;\n", "    SfdHn **pp;\n    s32 i;\n")]
L0 = """        pp = lbl_805CABA8.hn;
        for (i = 0; i < 8; i++, pp++) {
            h = *pp;
            if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {
                h->flag[n] = v;
            }
        }
"""
for dn, dec in (("ip", "    s32 i;\n    SfdHn **pp;\n"), ("pi", "    SfdHn **pp;\n    s32 i;\n")):
    for hn_, hb in (("h", "            SfdCondSet1(*pp, n, v);\n"), ("x", "            h = *pp;\n            if (fn_803F1378(h) == 0 && CondAllowed(h, n, v)) {\n                h->flag[n] = v;\n            }\n")):
        LI = "static inline void SfdCondSetAll(s32 n, s32 v) {\n" + dec + ("    SfdHn *h;\n" if hn_ == "x" else "") + "    pp = lbl_805CABA8.hn;\n    for (i = 0; i < 8; i++, pp++) {\n" + hb.replace("            ", "        ").replace("        SfdCondSet1", "        SfdCondSet1") + "    }\n}\n\n"
        REPL["L%s%s" % (dn, hn_)] = [(H0, B2 + LI + H0), (L0, "        SfdCondSetAll(n, v);\n"), ("    s32 i;\n    SfdHn **pp;\n    SfdHn *h;\n", "")]

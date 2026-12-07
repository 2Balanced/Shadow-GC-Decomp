"""Wave 53 (C3): fn_803D1568, 100 and 255 through one named variable (retail has both in r0)."""
SCORE = ["fn_803D1568"]
A = "/* Create. */\nSfxAHn *fn_803D1568(void) {"
B = "/* Finish. */"
D = "    SfxAHn *hn = sfxa_search_free();\n"
P2 = "    hn->param2 = 100;\n"
A2 = "    hn->alpha2 = 0xFF;\n"
LO = [(A, "#pragma opt_lifetimes off\n" + A), (B, "#pragma opt_lifetimes reset\n" + B)]
V = [(D, D + "    int v;\n"), (P2, "    v = 100;\n    hn->param2 = v;\n"), (A2, "    v = 0xFF;\n    hn->alpha2 = v;\n")]
VU = [(D, D + "    unsigned int v;\n"), (P2, "    v = 100;\n    hn->param2 = v;\n"), (A2, "    v = 0xFF;\n    hn->alpha2 = v;\n")]
VD = [(D, "    int v;\n" + D), (P2, "    v = 100;\n    hn->param2 = v;\n"), (A2, "    v = 0xFF;\n    hn->alpha2 = v;\n")]
REPL = {
 "v": V,
 "v_lo": V + LO,
 "vu_lo": VU + LO,
 "vd_lo": VD + LO,
}
PO = [(A, "#pragma opt_propagation off\n" + A), (B, "#pragma opt_propagation reset\n" + B)]
REPL["v_lo_po"] = V + LO + PO
REPL["vd_lo_po"] = VD + LO + PO
REPL["v_po"] = V + PO
REPL["po"] = PO
REPL["lo_po"] = LO + PO
BODY = "    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    hn->param2 = 100;\n    hn->busy = 1;\n    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    hn->alpha2 = 0xFF;\n"
IB = "    int v;\n    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    v = 100;\n    hn->param2 = v;\n    hn->busy = 1;\n    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    v = 0xFF;\n    hn->alpha2 = v;\n"
INL = "static inline void sfxa_init_hn(SfxAHn *hn) {\n" + IB + "}\n\n"
LO2 = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + A), (B, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + B)]
LO3 = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + A), (B, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + B)]
REPL["inl"] = [(A, INL + A), (BODY, "    sfxa_init_hn(hn);\n")] + LO2
REPL["inl_pre"] = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + INL + A), (BODY, "    sfxa_init_hn(hn);\n"), (B, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + B)]
INL2 = "static inline void sfxa_init_hn(SfxAHn *hn, int v) {\n    hn->param0 = 0;\n    hn->param1 = 0x1F;\n    hn->param2 = v;\n    hn->busy = 1;\n    hn->alpha0 = 0;\n    hn->alpha1 = 0x7F;\n    v = 0xFF;\n    hn->alpha2 = v;\n}\n\n"
REPL["inlp"] = [(A, INL2 + A), (BODY, "    sfxa_init_hn(hn, 100);\n")] + LO2
REPL["inlp_pre"] = [(A, "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + INL2 + A), (BODY, "    sfxa_init_hn(hn, 100);\n"), (B, "#pragma opt_lifetimes reset\n#pragma opt_propagation reset\n" + B)]
OLDF = "    SfxAHn *hn = sfxa_search_free();\n    if (hn == 0) {\n        return hn;\n    }\n" + BODY + "    sfxa_pool.count++;\n    hn->used = 1;\n    return hn;\n"
def mk(decl_first, reuse_i, lo=True):
    loop = ("    SfxAHn *hn = sfxa_pool.hn;\n" + ("" if reuse_i else "    int v;\n") + "    int i;\n" if not decl_first else
            ("" if reuse_i else "    int v;\n") + "    SfxAHn *hn = sfxa_pool.hn;\n    int i;\n")
    vn = "i" if reuse_i else "v"
    st = BODY.replace("    hn->param2 = 100;\n", "    %s = 100;\n    hn->param2 = %s;\n" % (vn, vn)).replace("    hn->alpha2 = 0xFF;\n", "    %s = 0xFF;\n    hn->alpha2 = %s;\n" % (vn, vn))
    body = loop + "    for (i = 0; i < sfxa_pool.max; i++, hn++) {\n        if (hn->used == 0) {\n            goto found;\n        }\n    }\n    return 0;\nfound:\n" + st + "    sfxa_pool.count++;\n    hn->used = 1;\n    return hn;\n"
    inl = "static inline SfxAHn *sfxa_create(void) {\n" + body + "}\n\n"
    r = [(A, inl + A), (OLDF, "    return sfxa_create();\n")]
    return r + (LO2 if lo else [])
REPL["c_v"] = mk(False, False)
REPL["c_vf"] = mk(True, False)
REPL["c_i"] = mk(False, True)
REPL["c_i_on"] = mk(False, True, False)

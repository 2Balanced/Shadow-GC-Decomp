"""Wave 43: EggShadowAndroid::vfDisp_0x64.  Wave 42's propagation-off form with the handle in a
local has retail's registers and leaves the motion table temporary's address formed at its
construction (4 rows); these variants keep propagation off and stop that address from being
shared with the call's argument (common subexpressions off, other pragma pairs, the table filled
by a helper)."""
SCORE = ["vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"]
F = "void EggShadowAndroid::vfDisp_0x64() {"
E = "void EggShadowAndroid::vfDisp_0x08() {"
B = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
"""
H = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    u32 handle = fn_80078C88()->GetHandle(0xC);
    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
"""


def prag(on, off):
    return [(F, "".join("#pragma %s off\n" % p for p in on) + F),
            (E, "".join("#pragma %s reset\n" % p for p in on) + E)]


REPL = {}
COMBOS = {
    "pc": ["opt_propagation", "opt_common_subs"],
    "c": ["opt_common_subs"],
    "pl": ["opt_propagation", "opt_lifetimes"],
    "pd": ["opt_propagation", "opt_dead_assignments"],
    "pli": ["opt_propagation", "opt_loop_invariants"],
    "pcl": ["opt_propagation", "opt_common_subs", "opt_lifetimes"],
}
for n, ps in COMBOS.items():
    REPL[n + "_h"] = prag(ps, None) + [(B, H)]
    REPL[n] = prag(ps, None)
# the table filled through a helper taking a reference
FILL = """inline const EnemyMotionTable &FillTable_(EnemyMotionTable &t, const EnemyMotionEntry *e, s32 c) {
    t.entries = e;
    t.count = c;
    return t;
}
"""
REPL["p_h_fill"] = [(F, "#pragma opt_propagation off\n" + FILL + F), (E, "#pragma opt_propagation reset\n" + E),
                    (B, H.replace("    m_render", "    EnemyMotionTable table;\n    m_render").replace(
                        "MotionTable(lbl_805F8670, 1)", "FillTable_(table, lbl_805F8670, 1)"))]
# fn_802CDB08 (extern "C", so the declaration does not change its symbol) taking the table by value
DECL = """boost::shared_ptr<EnemyRender> fn_802CDB08(int slot, const EnemyMotionTable &table, void *model,
                                           void *motion);"""
DECLV = """boost::shared_ptr<EnemyRender> fn_802CDB08(int slot, EnemyMotionTable table, void *model,
                                           void *motion);"""
MKV = "inline EnemyMotionTable MakeTable_(const EnemyMotionEntry *e, s32 c) {\n    EnemyMotionTable t;\n    t.entries = e;\n    t.count = c;\n    return t;\n}\n"
PO = [(F, "#pragma opt_propagation off\n" + F), (E, "#pragma opt_propagation reset\n" + E)]
REPL["byval_p_h"] = [(DECL, DECLV)] + PO + [(B, H)]
REPL["byval_np_h"] = [(DECL, DECLV), (B, H)]
REPL["byval_np"] = [(DECL, DECLV)]
REPL["byval_p_h_make"] = [(DECL, DECLV), (F, "#pragma opt_propagation off\n" + MKV + F), (E, "#pragma opt_propagation reset\n" + E),
                          (B, H.replace("MotionTable(lbl_805F8670, 1)", "MakeTable_(lbl_805F8670, 1)"))]
REPL["byval_np_h_make"] = [(DECL, DECLV), (F, MKV + F),
                          (B, H.replace("MotionTable(lbl_805F8670, 1)", "MakeTable_(lbl_805F8670, 1)"))]
REPL["ps_h"] = prag(["opt_propagation", "scheduling"], None) + [(B, H)]
REPL["s_np"] = prag(["scheduling"], None)
FILLV = """inline void FillTableV_(EnemyMotionTable &t, const EnemyMotionEntry *e, s32 c) {
    t.entries = e;
    t.count = c;
}
"""
FILLP = """inline void FillTableP_(EnemyMotionTable *t, const EnemyMotionEntry *e, s32 c) {
    t->entries = e;
    t->count = c;
}
"""
def fillv(helper, call, decl_at="call", prop=True, cs=False):
    pre = ("#pragma opt_propagation off\n" if prop else "") + ("#pragma opt_common_subs off\n" if cs else "")
    post = ("#pragma opt_propagation reset\n" if prop else "") + ("#pragma opt_common_subs reset\n" if cs else "")
    body = H.replace("    m_render", "    " + call + "\n    m_render").replace("MotionTable(lbl_805F8670, 1)", "table")
    if decl_at == "call":
        body = body.replace("    " + call, "    EnemyMotionTable table;\n    " + call)
    elif decl_at == "top":
        body = "    EnemyMotionTable table;\n" + body
    return [(F, pre + helper + F), (E, post + E), (B, body)]
REPL["fv_call"] = fillv(FILLV, "FillTableV_(table, lbl_805F8670, 1);")
REPL["fv_top"] = fillv(FILLV, "FillTableV_(table, lbl_805F8670, 1);", "top")
REPL["fp_call"] = fillv(FILLP, "FillTableP_(&table, lbl_805F8670, 1);")
REPL["fp_top"] = fillv(FILLP, "FillTableP_(&table, lbl_805F8670, 1);", "top")
REPL["fv_call_cs"] = fillv(FILLV, "FillTableV_(table, lbl_805F8670, 1);", cs=True)
REPL["fp_call_cs"] = fillv(FILLP, "FillTableP_(&table, lbl_805F8670, 1);", cs=True)
REPL["fv_call_np"] = fillv(FILLV, "FillTableV_(table, lbl_805F8670, 1);", prop=False)
for p in ["opt_strength_reduction", "opt_dead_code", "peephole", "opt_unroll_loops", "opt_lifetimes", "opt_dead_assignments", "opt_loop_invariants"]:
    REPL["only_" + p + "_h"] = prag([p], None) + [(B, H)]
def lvl(n, extra=""):
    return [(F, "#pragma optimization_level %d\n" % n + extra + F), (E, "#pragma optimization_level reset\n" + E)]
for n in (1, 2, 3):
    REPL["lvl%d_h" % n] = lvl(n) + [(B, H)]
    REPL["lvl%d" % n] = lvl(n)
REPL["gopt_off_h"] = [(F, "#pragma global_optimizer off\n" + F), (E, "#pragma global_optimizer reset\n" + E), (B, H)]
SELF = "    EggShadowAndroid *self = this;\n"
SELFC = "    EggShadowAndroid *const self = this;\n"
for pn, ps in (("d", ["opt_dead_assignments"]), ("pd", ["opt_propagation", "opt_dead_assignments"]), ("p", ["opt_propagation"]), ("n", [])):
    for hn, body in (("h", H), ("b", B)):
        for sn, s in (("self", SELF), ("selfc", SELFC), ("selfv", SELF + "    (void)self;\n")):
            REPL["S_%s_%s_%s" % (pn, hn, sn)] = (prag(ps, None) if ps else []) + [(B, s + body)]
REPL["T_cond"] = [(B, B.replace("m_enemy->m_motionBase, 5)", "m_enemy->m_motionBase, m_enemy != 0 ? 5 : 6)"))]
REPL["T_cond2"] = [(B, B.replace("GetHandle(0xC)", "GetHandle(m_enemy != 0 ? 0xC : 0xD)"))]
REPL["T_start"] = [(B, "    if (m_enemy == 0) {\n        return;\n    }\n" + B)]
REPL["T_end"] = [(B, B + "    if (m_render.get() == 0) {\n        m_noGround = 1;\n    }\n")]
REPL["T_loop1"] = [(B, "    for (int k = 0; k < 1; k++) {\n" + B + "    }\n")]
REPL["T_dowhile"] = [(B, "    do {\n" + B + "    } while (0);\n")]
REPL["T_mid"] = [(B, B.replace("    void *motion", "    if (m_enemy == 0) {\n        return;\n    }\n    void *motion"))]
END_IF0 = "    if (0) {\n        m_noGround = 1;\n    }\n"
END_NEVER = "    bool never = false;\n    if (never) {\n        m_noGround = 1;\n    }\n"
END_DEAD = "    int dead;\n    if (m_enemy != 0) {\n        dead = 1;\n    }\n"
END_DEAD2 = "    int dead;\n    if (model != 0) {\n        dead = 1;\n    }\n"
for nm, end in (("if0", END_IF0), ("never", END_NEVER), ("dead", END_DEAD), ("dead2", END_DEAD2)):
    for pn, ps in (("n", []), ("dc", ["opt_dead_code"]), ("da", ["opt_dead_assignments"]), ("dcda", ["opt_dead_code", "opt_dead_assignments"])):
        REPL["Z_%s_%s" % (nm, pn)] = (prag(ps, None) if ps else []) + [(B, B + end)]
GH = ("#define CHARACTER_FILES_GET_HANDLE_EXTERN\n", "")
REPL["G_inline"] = [GH]
REPL["G_inline_h"] = [GH, (B, H)]
REPL["G_inline_p_h"] = [GH] + prag(["opt_propagation"], None) + [(B, H)]
HELP_S = """static inline boost::shared_ptr<EnemyRender> CreateRender_(EggShadowAndroid *self) {
    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, self->m_enemy->m_motionBase, 5);
    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");
    EnemyMotionTable table;
    table.entries = lbl_805F8670;
    table.count = 1;
    return fn_802CDB08(self->m_enemy->m_motionBase, table, model, motion);
}
"""
HELP_S2 = HELP_S.replace("CreateRender_", "CreateRender2_").replace("    EnemyMotionTable table;\n    table.entries = lbl_805F8670;\n    table.count = 1;\n", "").replace(", table, model", ", MotionTable(lbl_805F8670, 1), model")
REPL["I_static"] = [(F, HELP_S + F), (B, "    m_render = CreateRender_(this);\n")]
REPL["I_static2"] = [(F, HELP_S2 + F), (B, "    m_render = CreateRender2_(this);\n")]
REPL["I_static_p"] = [(F, "#pragma opt_propagation off\n" + HELP_S + F), (E, "#pragma opt_propagation reset\n" + E), (B, "    m_render = CreateRender_(this);\n")]
def ind(t):
    return "".join("    " + l + "\n" for l in t.rstrip("\n").split("\n"))
LINES = B.rstrip("\n").split("\n")
REPL["K_switch0"] = [(B, "    switch (0) {\n    default:\n" + ind(B) + "    }\n")]
REPL["K_switchm"] = [(B, "    switch (m_noGround) {\n    default:\n" + ind(B) + "    }\n")]
REPL["K_forbreak"] = [(B, "    for (;;) {\n" + ind(B) + "        break;\n    }\n")]
REPL["K_whileret"] = [(B, "    while (true) {\n" + ind(B) + "        return;\n    }\n")]
REPL["K_goto"] = [(B, "    goto start;\nstart:\n" + B)]
REPL["K_goto_mid"] = [(B, "\n".join(LINES[:2]) + "\n    goto next;\nnext:\n" + "\n".join(LINES[2:]) + "\n")]
REPL["K_label_mid"] = [(B, "\n".join(LINES[:2]) + "\nnext:\n" + "\n".join(LINES[2:]) + "\n")]
REPL["K_if1"] = [(B, "    if (1) {\n" + ind(B) + "    }\n")]
REPL["K_switch0_dc"] = prag(["opt_dead_code"], None) + [(B, "    switch (0) {\n    default:\n" + ind(B) + "    }\n")]
REPL["K_forbreak_dc"] = prag(["opt_dead_code"], None) + [(B, "    for (;;) {\n" + ind(B) + "        break;\n    }\n")]
REPL["U_store_end"] = [(B, B + "    m_noGround = 0;\n")]
REPL["U_store_start"] = [(B, "    m_noGround = 0;\n" + B)]
REPL["U_two_end"] = [(B, B + "    m_noGround = 0;\n    m_noGround = 1;\n")]
GA = "inline int MotionBaseOf_(EggShadowAndroid *e) {\n    return e->m_enemy->m_motionBase;\n}\n"
GB = "inline Enemy *EnemyOf_(EnemyReferer *r) {\n    return r->m_enemy;\n}\n"
GC = "inline int SlotOf_(Enemy *e) {\n    return e->m_motionBase;\n}\n"
GD = "inline int MotionBaseOfC_(const EggShadowAndroid *e) {\n    return e->m_enemy->m_motionBase;\n}\n"
for nm, g, rep in (("a", GA, "MotionBaseOf_(this)"), ("b", GB, "EnemyOf_(this)->m_motionBase"), ("c", GC, "SlotOf_(m_enemy)"), ("d", GD, "MotionBaseOfC_(this)")):
    for which in ("both", "first", "second"):
        body = B
        if which in ("both", "first"):
            body = body.replace("fn_80012684(loader, m_enemy->m_motionBase", "fn_80012684(loader, " + rep)
        if which in ("both", "second"):
            body = body.replace("fn_802CDB08(m_enemy->m_motionBase", "fn_802CDB08(" + rep)
        REPL["V_%s_%s" % (nm, which)] = [(F, g + F), (B, body)]
        REPL["V_%s_%s_h" % (nm, which)] = [(F, g + F), (B, body.replace("    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), \"SHADOW.MTP\");\n", "    u32 handle = fn_80078C88()->GetHandle(0xC);\n    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");\n"))]
CALLT = "    m_render = fn_802CDB08(m_enemy->m_motionBase, table, model, motion);\n"
B3 = B.split("    m_render")[0]
H3 = H.split("    m_render")[0]
for hn, base in (("b", B3), ("h", H3)):
    REPL["N_assign_" + hn] = [(B, base + "    EnemyMotionTable table;\n    table.entries = lbl_805F8670;\n    table.count = 1;\n" + CALLT)]
    REPL["N_ctor_" + hn] = [(B, base + "    MotionTable table(lbl_805F8670, 1);\n" + CALLT)]
    REPL["N_agg_" + hn] = [(B, base + "    EnemyMotionTable table = {lbl_805F8670, 1};\n" + CALLT)]
    REPL["N_top_" + hn] = [(B, "    EnemyMotionTable table;\n" + base + "    table.entries = lbl_805F8670;\n    table.count = 1;\n" + CALLT)]
DECLM = """struct MotionTable;
extern "C" boost::shared_ptr<EnemyRender> fn_802CDB08(int slot, const MotionTable &table, void *model,
                                           void *motion);"""
REPL["M_p_h"] = [(DECL, DECL.replace("fn_802CDB08", "fn_802CDB08_unused_"))] + [(F, DECLM.replace("struct MotionTable;\n", "") + "\n" + F)] + prag(["opt_propagation"], None) + [(B, H)]
REPL["M_np"] = [(DECL, DECL.replace("fn_802CDB08", "fn_802CDB08_unused_"))] + [(F, DECLM.replace("struct MotionTable;\n", "") + "\n" + F)]
def prag2(states):
    pre = "".join("#pragma %s %s\n" % (p, s) for p, s in states)
    post = "".join("#pragma %s reset\n" % p for p, s in states)
    return [(F, pre + F), (E, post + E)]
for nm, st in (("pa", [("opt_pointer_analysis", "on")]),
               ("pa_p", [("opt_pointer_analysis", "on"), ("opt_propagation", "off")]),
               ("pa_d", [("opt_pointer_analysis", "on"), ("opt_dead_assignments", "off")]),
               ("pa_c", [("opt_pointer_analysis", "on"), ("opt_common_subs", "off")]),
               ("pa_l", [("opt_pointer_analysis", "on"), ("opt_lifetimes", "off")]),
               ("pa_li", [("opt_pointer_analysis", "on"), ("opt_loop_invariants", "off")]),
               ("fc_off", [("float_constants", "off")]), ("bclr_off", [("ppc_opt_bclr_bcctr", "off")]),
               ("pc_l", [("opt_propagation", "off"), ("opt_lifetimes", "off")]),
               ("p_li", [("opt_propagation", "off"), ("opt_loop_invariants", "off")])):
    REPL["Q_" + nm] = prag2(st)
    REPL["Q_" + nm + "_h"] = prag2(st) + [(B, H)]

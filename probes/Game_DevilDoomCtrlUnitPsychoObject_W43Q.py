"""Wave 43: PsychoObjectControl::Tick with common subexpressions off (130 rows to 64) and the
shapes of earlier waves on top of it."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
H = "int DevilDoomCtrlUnit_PsychoObjectControl::Tick(float dt) {\n"
SRC = open("src/Game/DevilDoomCtrlUnitPsychoObject.cpp", encoding="utf-8").read()
s = SRC.index(H)
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
def cs(body, extra=(), more=""):
    t = FN
    for a, b in extra:
        assert a in t, a
        t = t.replace(a, b, 1)
    return [(FN, "#pragma opt_common_subs off\n" + more + t + "#pragma opt_common_subs reset\n" + ("" if not more else more.replace(" off\n", " reset\n").replace(" on\n", " reset\n")))]
L1 = "        PsychoObjectNode *list = 0;\n        int total = 0;\n"
REPL = {
    "cs": cs(None),
    "cs_total_first": cs(None, [(L1, "        int total = 0;\n        PsychoObjectNode *list = 0;\n")]),
    "cs_total_top": cs(None, [(L1, "        PsychoObjectNode *list = 0;\n        total = 0;\n"), (H, H + "    int total;\n")]),
    "cs_total_top2": cs(None, [(L1, "        PsychoObjectNode *list = 0;\n        total = 0;\n"), ("    if (m_owner->field_0x19C != 1) {\n", "    int total;\n    if (m_owner->field_0x19C != 1) {\n")]),
    "cs_lt": cs(None, (), "#pragma opt_lifetimes off\n"),
    "cs_li": cs(None, (), "#pragma opt_loop_invariants off\n"),
    "cs_sr": cs(None, (), "#pragma opt_strength_reduction off\n"),
    "cs_pa": cs(None, (), "#pragma opt_pointer_analysis on\n"),
}
SELF = [(H, H + "    DevilDoomCtrlUnit_PsychoObjectControl *const self = this;\n")]
REPL["cs_self"] = cs(None, SELF + [("fn_801D53C4(fn_80053164(), 0x8136, 0, this, 2, 0, 3);", "fn_801D53C4(fn_80053164(), 0x8136, 0, self, 2, 0, 3);")])

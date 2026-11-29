"""Wave 42: BkWormBase::CreateLockons - early returns and scopes around the weapon (retail weapon r28,
counter r27)."""
SRC = open("src/Game/BkWorm.cpp", encoding="utf-8").read()
SCORE = ["CreateLockons__10BkWormBaseFv"]
s = SRC.index("#pragma opt_propagation off\nvoid BkWormBase::CreateLockons() {")
e = SRC.index("#pragma opt_propagation reset\n", s) + len("#pragma opt_propagation reset\n")
FN = SRC[s:e]
LOOPBODY = FN[FN.index("        m_lockons[i] = "):FN.rindex("    }\n}\n")]
W = "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];\n"
def mk(body, prag=True):
    t = "void BkWormBase::CreateLockons() {\n" + body + "}\n"
    if prag:
        t = "#pragma opt_propagation off\n" + t + "#pragma opt_propagation reset\n"
    return [(FN, t)]
L = "    for (i = 0; i < weapon.count; i++) {\n" + LOOPBODY + "    }\n"
REPL = {
  "blk_w": mk("    int i;\n    {\n" + W + L + "    }\n"),
  "blk_w_nop": mk("    int i;\n    {\n" + W + L + "    }\n", False),
  "blk_i": mk(W + "    {\n    int i;\n" + L + "    }\n"),
  "blk_i_nop": mk(W + "    {\n    int i;\n" + L + "    }\n", False),
  "if_guard": mk("    int i;\n" + W + "    if (weapon.count > 0) {\n" + L + "    }\n"),
  "if_guard_nop": mk("    int i;\n" + W + "    if (weapon.count > 0) {\n" + L + "    }\n", False),
  "w_in_if": mk("    int i;\n    if (lbl_804C97C0[m_params.WeaponType].count > 0) {\n" + W + L + "    }\n"),
  "i0_blk": mk("    int i = 0;\n    {\n" + W + L.replace("for (i = 0;", "for (;") + "    }\n"),
  "i_after_w_blk": mk("    {\n" + W + "    int i;\n" + L + "    }\n"),
  "i_after_w_blk_nop": mk("    {\n" + W + "    int i;\n" + L + "    }\n", False),
}

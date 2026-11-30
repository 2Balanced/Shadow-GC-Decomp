"""Wave 43: BkWormBase::CreateLockons - retail this r31, offset r30, address r29, weapon r28,
counter r27 (GC/2.7 with propagation off: counter r28, weapon r27)."""
SRC = open("src/Game/BkWorm.cpp", encoding="utf-8").read()
SCORE = ["CreateLockons__10BkWormBaseFv"]
s = SRC.index("#pragma opt_propagation off\nvoid BkWormBase::CreateLockons() {")
e = SRC.index("#pragma opt_propagation reset\n", s) + len("#pragma opt_propagation reset\n")
FN = SRC[s:e]
LOOPBODY = FN[FN.index("        m_lockons[i] = "):FN.rindex("    }\n}\n")]
W = "    const WormWeapon &weapon = lbl_804C97C0[m_params.WeaponType];\n"
def mk(body, prag=True, pre=""):
    t = "void BkWormBase::CreateLockons() {\n" + body + "}\n"
    if prag:
        t = "#pragma opt_propagation off\n" + t + "#pragma opt_propagation reset\n"
    return [(FN, pre + t)]
L = "    for (i = 0; i < weapon.count; i++) {\n" + LOOPBODY + "    }\n"
LF = "    for (int i = 0; i < weapon.count; i++) {\n" + LOOPBODY + "    }\n"
REPL = {
  "base": [],
  "w_first": mk(W + "    int i;\n" + L),
  "w_first_for": mk(W + LF),
  "w_first_nop": mk(W + "    int i;\n" + L, False),
  "w_first_for_nop": mk(W + LF, False),
  "self_w_i": mk("    BkWormBase *const self = this;\n" + W.replace("m_params", "self->m_params") + "    int i;\n" + L.replace("m_lockons", "self->m_lockons")),
  "self_i_w": mk("    BkWormBase *const self = this;\n    int i;\n" + W.replace("m_params", "self->m_params") + L.replace("m_lockons", "self->m_lockons")),
  "cnt_local": mk("    int i;\n" + W + "    int count = weapon.count;\n" + L.replace("i < weapon.count", "i < count")),
  "w_ptr_first": mk("    const WormWeapon *weapon = &lbl_804C97C0[m_params.WeaponType];\n    int i;\n" + L.replace("weapon.count", "weapon->count")),
  "while_w_first": mk(W + "    int i = 0;\n    while (i < weapon.count) {\n" + LOOPBODY + "        i++;\n    }\n"),
}
REPL["nop"] = mk("    int i;\n" + W + L, False)

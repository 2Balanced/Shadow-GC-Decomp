"""Wave 43: NpcSonicType::UpdateAttack with copy propagation on (the WatchJump arguments need it),
looking for retail's table r3 / offset r0 in the homing-attack checks."""
SA = "UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"
SCORE = [SA]
PO = "#pragma opt_propagation off\nvoid NpcSonicType::UpdateAttack(float dt) {"
F = "void NpcSonicType::UpdateAttack(float dt) {"
NOP = (PO, F)
CPN = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {\n    const UnkCharaParam_804F1834 *table = lbl_804F1834;\n    return table[Fields(player)->m_kind];\n}\n"
def cp(body, pre="", nop=True):
    r = [(CPN, pre + "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {\n" + body + "}\n")]
    return ([NOP] if nop else []) + r
REPL = {
  "base": [],
  "loop1": cp("    int kind;\n    for (int n = 0; n < 1; n++) {\n        kind = Fields(player)->m_kind;\n    }\n    return lbl_804F1834[kind];\n"),
  "loop1_tl": cp("    const UnkCharaParam_804F1834 *table = lbl_804F1834;\n    int kind;\n    for (int n = 0; n < 1; n++) {\n        kind = Fields(player)->m_kind;\n    }\n    return table[kind];\n"),
  "loop1_tbl": cp("    const UnkCharaParam_804F1834 *table;\n    for (int n = 0; n < 1; n++) {\n        table = lbl_804F1834;\n    }\n    return table[Fields(player)->m_kind];\n"),
  "loop1_p": cp("    PlayerBase *p;\n    for (int n = 0; n < 1; n++) {\n        p = player;\n    }\n    return lbl_804F1834[Fields(p)->m_kind];\n"),
  "dowhile": cp("    int kind;\n    do {\n        kind = Fields(player)->m_kind;\n    } while (0);\n    return lbl_804F1834[kind];\n"),
  "loop1_prop": cp("    int kind;\n    for (int n = 0; n < 1; n++) {\n        kind = Fields(player)->m_kind;\n    }\n    return lbl_804F1834[kind];\n", nop=False),
}
C1 = """            if (fn_80014E34(&Fields(m_npc.get())->m_flags, 2) &&
                CharaParam(m_npc.get()).m_canHomingAttack) {
                new AttackJump(&m_attackJump, m_npc, m_target, true, -1.0f);
            }
"""
C1N = """            if (fn_80014E34(&Fields(m_npc.get())->m_flags, 2)) {
                if (CharaParam(m_npc.get()).m_canHomingAttack) {
                    new AttackJump(&m_attackJump, m_npc, m_target, true, -1.0f);
                }
            }
"""
C2 = """            if (horizontal < 70.0f && CharaParam(m_npc.get()).m_canHomingAttack) {
                new AttackJump(&m_attackJump, m_npc, m_target, true, -1.0f);
                m_state = 1;
            } else if"""
DIRECT = "lbl_804F1834[Fields(m_npc.get())->m_kind]"
PLAIN = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {\n    return lbl_804F1834[Fields(player)->m_kind];\n}\n"
REPL.update({
  "nest1": [NOP, (C1, C1N)],
  "nest1_plain": [NOP, (C1, C1N), (CPN, PLAIN)],
  "nest1_direct": [NOP, (C1, C1N.replace("CharaParam(m_npc.get())", DIRECT))],
  "direct_both": [NOP, (C1, C1.replace("CharaParam(m_npc.get())", DIRECT)), (C2, C2.replace("CharaParam(m_npc.get())", DIRECT))],
  "nest1_prop": [(C1, C1N)],
})
REPL.update({
  "cp_under_po": [NOP, (CPN, "#pragma opt_propagation off\n" + CPN + "#pragma opt_propagation reset\n")],
  "pass_ref": [(WJ, "                new WatchJump(m_npc, (const weak_ptr<PlayerBase> &)weak_ptr<PlayerBase>(), 0.0f);\n")] if False else [],
})
WJ = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);\n"
PASS = "template <class T> inline const T &PassRef_(const T &x) {\n    return x;\n}\n"
REPL.update({
  "pass_ref": [(WJ, "                new WatchJump(m_npc, (const weak_ptr<PlayerBase> &)weak_ptr<PlayerBase>(), 0.0f);\n")],
  "pass_fn": [(CPN, CPN + PASS), (WJ, "                new WatchJump(m_npc, PassRef_(weak_ptr<PlayerBase>()), 0.0f);\n")],
  "paren": [(WJ, "                new WatchJump(m_npc, (weak_ptr<PlayerBase>()), 0.0f);\n")],
  "ctor_t": [(WJ, "                new WatchJump(m_npc, weak_ptr<PlayerBase>(weak_ptr<PlayerBase>()), 0.0f);\n")],
  "npcref": [(WJ, "                new WatchJump((const shared_ptr<Npc> &)m_npc, weak_ptr<PlayerBase>(), 0.0f);\n")],
  "thisnpc": [(WJ, "                new WatchJump(this->m_npc, weak_ptr<PlayerBase>(), 0.0f);\n")],
})

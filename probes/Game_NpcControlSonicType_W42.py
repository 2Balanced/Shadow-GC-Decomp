"""Wave 42: NpcSonicType::UpdateAttack: other optimiser pragmas instead of / with copy propagation
off (the homing-attack checks need the table in r3, the WatchJump arguments need propagation on)."""
SA = "UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"
SCORE = [SA]
PO = "#pragma opt_propagation off\nvoid NpcSonicType::UpdateAttack(float dt) {"
F = "void NpcSonicType::UpdateAttack(float dt) {"
NOP = (PO, F)
WJ = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);\n"
def prag(p, on_prop):
    return [(PO, p + "\n" + (PO if on_prop else F))]
REPL = {
  "base": [],
  "nop": [NOP],
  "inbody_reset": [(WJ, "#pragma opt_propagation reset\n" + WJ)],
  "inbody_on": [(WJ, "#pragma opt_propagation on\n" + WJ)],
}
for p in ["opt_common_subs off", "opt_lifetimes off", "opt_dead_assignments off", "opt_strength_reduction off",
          "opt_loop_invariants off", "opt_dead_code off", "scheduling off", "peephole off", "opt_unroll_loops off",
          "opt_vectorize_loops off", "optimizewithasm off", "opt_findoptimalunrollfactor off"]:
    k = p.split()[0]
    REPL["on_" + k] = prag("#pragma " + p, False)
    REPL["off_" + k] = prag("#pragma " + p, True)
IFW = """            if (vertical > 10.0f) {
                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);
            }
            m_state = 0;
"""
REPL.update({
  "w_braces": [(WJ, "                { new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f); }\n")],
  "w_comma": [(WJ, "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f), (void)0;\n")],
  "w_void": [(WJ, "                static_cast<void>(new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f));\n")],
  "w_typedef": [(WJ, "                typedef weak_ptr<PlayerBase> WeakPlayer;\n                new WatchJump(m_npc, WeakPlayer(), 0.0f);\n")],
  "w_nobrace": [(IFW, "            if (vertical > 10.0f)\n                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);\n            m_state = 0;\n")],
  "w_state_first": [(IFW, "            m_state = 0;\n            if (vertical > 10.0f) {\n                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);\n            }\n")],
  "w_dbl": [(WJ, "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0);\n")],
  "w_int": [(WJ, "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0);\n")],
})
REPL["sched_off_p"] = [(PO, "#pragma scheduling off\n" + PO), ("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n#pragma scheduling reset\n")]
REPL["sched_off_np"] = [(PO, "#pragma scheduling off\n" + F), ("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n#pragma scheduling reset\n")]
CPN = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {\n    const UnkCharaParam_804F1834 *table = lbl_804F1834;\n    return table[Fields(player)->m_kind];\n}\n"
def cp(body, pre=""):
    return [NOP, (CPN, pre + "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {\n" + body + "}\n")]
HT = "inline const UnkCharaParam_804F1834 *ParamTable() {\n    return lbl_804F1834;\n}\n"
HE = "inline const UnkCharaParam_804F1834 &ParamEntry(s32 kind, const UnkCharaParam_804F1834 *table) {\n    return table[kind];\n}\n"
HE2 = "inline const UnkCharaParam_804F1834 &ParamEntry2(const UnkCharaParam_804F1834 *table, s32 kind) {\n    return table[kind];\n}\n"
REPL.update({
  "np_tablefn": cp("    return ParamTable()[Fields(player)->m_kind];\n", HT),
  "np_tablefn_local": cp("    const UnkCharaParam_804F1834 *table = ParamTable();\n    return table[Fields(player)->m_kind];\n", HT),
  "np_entry_rev": cp("    return ParamEntry(Fields(player)->m_kind, lbl_804F1834);\n", HE),
  "np_entry": cp("    return ParamEntry2(lbl_804F1834, Fields(player)->m_kind);\n", HE2),
  "np_entry_rev_tf": cp("    return ParamEntry(Fields(player)->m_kind, ParamTable());\n", HT + HE),
  "np_entry_tf": cp("    return ParamEntry2(ParamTable(), Fields(player)->m_kind);\n", HT + HE2),
  "np_comma": cp("    const UnkCharaParam_804F1834 *table;\n    return (table = lbl_804F1834, table[Fields(player)->m_kind]);\n"),
  "np_offset_first": cp("    u32 offset = Fields(player)->m_kind * sizeof(UnkCharaParam_804F1834);\n    return *(const UnkCharaParam_804F1834 *)((const char *)lbl_804F1834 + offset);\n"),
})

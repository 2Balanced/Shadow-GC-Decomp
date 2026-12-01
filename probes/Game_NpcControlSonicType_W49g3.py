"""Wave 49 (g3): UpdateAttack. The weak_ptr temporary's address (schedtrace: kept in a vreg and
copied to r5, the copy deleted by the allocator, so the block is rescheduled with addi r5 first)."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
NL = chr(10)
P = "#pragma opt_propagation off" + NL + "void NpcSonicType::UpdateAttack(float dt) {"
W = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);"
REPL = {
    "base": [],
    "noprag": [(P, "void NpcSonicType::UpdateAttack(float dt) {")],
}
CP = ("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL)
NP = (P, "void NpcSonicType::UpdateAttack(float dt) {")
def cp(body):
    return [NP, (CP, body)]
REPL.update({
    "np_defarg": [NP, ("inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {" + NL + CP,
                       "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player, const UnkCharaParam_804F1834 *table = lbl_804F1834) {" + NL + "    return table[Fields(player)->m_kind];" + NL)],
    "np_twodef": cp("    const UnkCharaParam_804F1834 *table;" + NL + "    table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL),
    "np_kindfirst": cp("    int kind = Fields(player)->m_kind;" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[kind];" + NL),
    "np_ptradd": cp("    return *(lbl_804F1834 + Fields(player)->m_kind);" + NL),
    "np_idxrev": cp("    return Fields(player)->m_kind[lbl_804F1834];" + NL),
    "np_kindlast": cp("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    int kind;" + NL + "    kind = Fields(player)->m_kind;" + NL + "    return table[kind];" + NL),
    "np_u32": cp("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[(u32)Fields(player)->m_kind];" + NL),
    "np_bytes": cp("    const char *table = (const char *)lbl_804F1834;" + NL + "    return *(const UnkCharaParam_804F1834 *)(table + Fields(player)->m_kind * sizeof(UnkCharaParam_804F1834));" + NL),
})
for pr in ("opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_dead_code off", "scheduling once", "peephole off"):
    REPL["pr_" + pr.replace(" ", "_")] = [(P, "#pragma " + pr + NL + "void NpcSonicType::UpdateAttack(float dt) {")]
REPL.update({
    "np_static": cp("    static const UnkCharaParam_804F1834 *const table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL),
    "np_reg": cp("    register const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL),
    "np_ref": cp("    const UnkCharaParam_804F1834 &first = lbl_804F1834[0];" + NL + "    return (&first)[Fields(player)->m_kind];" + NL),
    "np_inl": [NP, ("inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {" + NL + CP,
                    "inline const UnkCharaParam_804F1834 *CharaTable() {" + NL + "    return lbl_804F1834;" + NL + "}" + NL + "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    const UnkCharaParam_804F1834 *row = &table[Fields(player)->m_kind];" + NL + "    return *row;" + NL)],
})

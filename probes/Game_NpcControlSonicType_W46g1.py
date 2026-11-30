"""Wave 46 (g1): UpdateAttack."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
REPL = {"base": []}
NL = chr(10)
REPL["np"] = [("#pragma opt_propagation off" + NL + "void NpcSonicType::UpdateAttack", "void NpcSonicType::UpdateAttack")]
CP = "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL
bodies = {
    "kind_local": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    s32 kind = Fields(player)->m_kind;" + NL + "    return table[kind];" + NL,
    "kind_first": "    s32 kind = Fields(player)->m_kind;" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return table[kind];" + NL,
    "kind_int": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    int kind = Fields(player)->m_kind;" + NL + "    return table[kind];" + NL,
    "kind_u32": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    u32 kind = Fields(player)->m_kind;" + NL + "    return table[kind];" + NL,
    "plus": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return *(table + Fields(player)->m_kind);" + NL,
    "plus_rev": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return *(Fields(player)->m_kind + table);" + NL,
    "idx_rev": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    return Fields(player)->m_kind[table];" + NL,
    "ptr_local": "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    const UnkCharaParam_804F1834 *entry = &table[Fields(player)->m_kind];" + NL + "    return *entry;" + NL,
    "notable": "    return lbl_804F1834[Fields(player)->m_kind];" + NL,
    "notable_int": "    int kind = Fields(player)->m_kind;" + NL + "    return lbl_804F1834[kind];" + NL,
}
for k, b in bodies.items():
    REPL["np_" + k] = REPL["np"] + [(CP, b)]
    REPL["p_" + k] = [(CP, b)]
HD = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {" + NL
more = {
    "defarg": [(HD + CP, "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player, const UnkCharaParam_804F1834 *table = lbl_804F1834) {" + NL + "    return table[Fields(player)->m_kind];" + NL)],
    "constptr": [(CP, "    const UnkCharaParam_804F1834 *const table = lbl_804F1834;" + NL + "    return table[Fields(player)->m_kind];" + NL)],
    "byteoff": [(CP, "    const u8 *table = (const u8 *)lbl_804F1834;" + NL + "    return *(const UnkCharaParam_804F1834 *)(table + Fields(player)->m_kind * sizeof(UnkCharaParam_804F1834));" + NL)],
    "voidp": [(CP, "    const void *table = lbl_804F1834;" + NL + "    return ((const UnkCharaParam_804F1834 *)table)[Fields(player)->m_kind];" + NL)],
    "kind_then_table": [(CP, "    s32 kind = Fields(player)->m_kind;" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += kind;" + NL + "    return *table;" + NL)],
    "table_pluseq": [(CP, "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += Fields(player)->m_kind;" + NL + "    return *table;" + NL)],
}
for k, r in more.items():
    REPL["np_" + k] = REPL["np"] + r

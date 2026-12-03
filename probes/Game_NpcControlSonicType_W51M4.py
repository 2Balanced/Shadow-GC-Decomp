"""Wave 51 (M4): UpdateAttack without opt_propagation off (so the WatchJump temporary's address is
not a copy). CharaParam's table must be numbered before the kind: written-to inline parameters
stay variables ("a callee that writes to its parameter keeps an inlined argument in a variable")."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
NL = chr(10)
P = "#pragma opt_propagation off" + NL + "void NpcSonicType::UpdateAttack(float dt) {"
NP = (P, "void NpcSonicType::UpdateAttack(float dt) {")
CPB = ("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL +
       "    return table[Fields(player)->m_kind];")
T = "const UnkCharaParam_804F1834"
CPDEF = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {"
def body(b):
    return [NP, (CPB, b)]
def helper(h, b):
    return [NP, (CPDEF, h + NL + NL + CPDEF), (CPB, b)]
REPL = {
    "base": [],
    "np": [NP],
    "w_plus": body("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += Fields(player)->m_kind;" + NL + "    return *table;"),
    "e_kt": helper("inline %s &Entry(int kind, %s *table) {" % (T, T) + NL + "    return table[kind];" + NL + "}",
                   "    return Entry(Fields(player)->m_kind, lbl_804F1834);"),
    "e_tk": helper("inline %s &Entry(%s *table, int kind) {" % (T, T) + NL + "    return table[kind];" + NL + "}",
                   "    return Entry(lbl_804F1834, Fields(player)->m_kind);"),
    "e_kt_w": helper("inline %s &Entry(int kind, %s *table) {" % (T, T) + NL + "    table += kind;" + NL + "    return *table;" + NL + "}",
                   "    return Entry(Fields(player)->m_kind, lbl_804F1834);"),
    "e_tk_w": helper("inline %s &Entry(%s *table, int kind) {" % (T, T) + NL + "    table += kind;" + NL + "    return *table;" + NL + "}",
                   "    return Entry(lbl_804F1834, Fields(player)->m_kind);"),
    "e_tk_wk": helper("inline %s &Entry(%s *table, int kind) {" % (T, T) + NL + "    kind *= 1;" + NL + "    return table[kind];" + NL + "}",
                   "    return Entry(lbl_804F1834, Fields(player)->m_kind);"),
    "def_w": [NP, (CPDEF, "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player, const UnkCharaParam_804F1834 *table = lbl_804F1834) {"),
              (CPB, "    table += Fields(player)->m_kind;" + NL + "    return *table;")],
    "cp_tbl_w": [NP, (CPDEF, "inline const UnkCharaParam_804F1834 &CharaParam(const UnkCharaParam_804F1834 *table, PlayerBase *player) {"),
              (CPB, "    table += Fields(player)->m_kind;" + NL + "    return *table;"),
              ("CharaParam(m_npc.get())", "CharaParam(lbl_804F1834, m_npc.get())")],
    "cp_tbl_w2": [NP, (CPDEF, "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player, const UnkCharaParam_804F1834 *table) {"),
              (CPB, "    table += Fields(player)->m_kind;" + NL + "    return *table;"),
              ("CharaParam(m_npc.get())", "CharaParam(m_npc.get(), lbl_804F1834)")],
}
WP = body("    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += Fields(player)->m_kind;" + NL + "    return *table;")
TOP = ("void NpcSonicType::UpdateAttack(float dt) {" + NL, "void NpcSonicType::UpdateAttack(float dt) {" + NL + "    Npc *npc;" + NL)
CP = "CharaParam(m_npc.get())"
REPL["wp_assign"] = WP + [TOP, (CP, "CharaParam(npc = m_npc.get())")]
TOP2 = ("void NpcSonicType::UpdateAttack(float dt) {" + NL, "void NpcSonicType::UpdateAttack(float dt) {" + NL + "    PlayerBase *npc;" + NL)
REPL["wp_assign_pb"] = WP + [TOP2, (CP, "CharaParam(npc = m_npc.get())")]
# the player as a written parameter
def wpbody(pre):
    return body(pre + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += Fields(player)->m_kind;" + NL + "    return *table;")
REPL["wp_pw1"] = wpbody("    player = static_cast<PlayerBase *>(player);" + NL)
REPL["wp_pcopy"] = [NP, (CPB, "    PlayerBase *p = player;" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += Fields(p)->m_kind;" + NL + "    return *table;")]
REPL["wp_fields"] = [NP, (CPB, "    UnkPlayerFields_8006DE34 *fields = Fields(player);" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += fields->m_kind;" + NL + "    return *table;")]
REPL["wp_fields_c"] = [NP, (CPB, "    UnkPlayerFields_8006DE34 *const fields = Fields(player);" + NL + "    const UnkCharaParam_804F1834 *table = lbl_804F1834;" + NL + "    table += fields->m_kind;" + NL + "    return *table;")]

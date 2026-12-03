"""Wave 50 (L6): UpdateAttack under opt_propagation off. The WatchJump block's temporary address
(ADDI v, MR r5) has height 2 and is urgent in cycle 0 with the critical path 2; a delay that comes
through a local float (LFS + FMR, critical path 5) takes that urgency away."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
NL = chr(10)
W = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);"
REPL = {
    "base": [],
    "delay_local": [(W, "                float delay = 0.0f;" + NL + "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), delay);")],
    "delay_local_out": [("            if (vertical > 10.0f) {" + NL + W, "            if (vertical > 10.0f) {" + NL + "                float delay = 0.0f;" + NL + W.replace("0.0f)", "delay)"))],
    "delay_top": [("void NpcSonicType::UpdateAttack(float dt) {" + NL, "void NpcSonicType::UpdateAttack(float dt) {" + NL + "    float delay = 0.0f;" + NL), (W, W.replace("0.0f)", "delay)"))],
    "delay_const": [(W, "                const float delay = 0.0f;" + NL + "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), delay);")],
}
P = "#pragma opt_propagation off" + NL + "void NpcSonicType::UpdateAttack(float dt) {"
NP = (P, "void NpcSonicType::UpdateAttack(float dt) {")
NPR = ("#pragma opt_propagation reset" + NL, "")
CPU = "CharaParam(m_npc.get()).m_canHomingAttack"
REPL.update({
    "np_direct": [NP, (CPU, "lbl_804F1834[Fields(m_npc.get())->m_kind].m_canHomingAttack")],
})
S1 = "CharaParam(m_npc.get()).m_canHomingAttack) {" + NL + "                new AttackJump(&m_attackJump, m_npc, m_target, true, -1.0f);" + NL + "            }"
S2 = "horizontal < 70.0f && CharaParam(m_npc.get()).m_canHomingAttack"
CPDEF = "inline const UnkCharaParam_804F1834 &CharaParam(PlayerBase *player) {"
EXTRA = ("inline const UnkCharaParam_804F1834 &CharaParamD(PlayerBase *player) {" + NL + "    return lbl_804F1834[Fields(player)->m_kind];" + NL + "}" + NL + NL +
         "inline const UnkCharaParam_804F1834 *CharaTable() {" + NL + "    return lbl_804F1834;" + NL + "}" + NL + NL + CPDEF)
FORMS = {
    "F1": "CharaParam(m_npc.get()).m_canHomingAttack",
    "F2": "lbl_804F1834[Fields(m_npc.get())->m_kind].m_canHomingAttack",
    "F3": "CharaParamD(m_npc.get()).m_canHomingAttack",
    "F4": "CharaTable()[Fields(m_npc.get())->m_kind].m_canHomingAttack",
}
for a, fa in FORMS.items():
    for b, fb in FORMS.items():
        if a == "F1" and b == "F1":
            continue
        REPL["s_%s_%s" % (a, b)] = [NP, (CPDEF, EXTRA), (S1, S1.replace("CharaParam(m_npc.get()).m_canHomingAttack", fa)), (S2, "horizontal < 70.0f && " + fb)]
def body(name, b):
    return ("inline const UnkCharaParam_804F1834 &" + name + "(PlayerBase *player) {" + NL + b + NL + "}" + NL + NL)
EX2 = (body("CPa", "    return Fields(player)->m_kind[lbl_804F1834];") +
       body("CPb", "    return CharaTable()[Fields(player)->m_kind];") +
       body("CPc", "    return *(lbl_804F1834 + Fields(player)->m_kind);") +
       body("CPd", "    return *(Fields(player)->m_kind + lbl_804F1834);") +
       body("CPe", "    int kind = Fields(player)->m_kind;" + NL + "    return lbl_804F1834[kind];") +
       body("CPf", "    const UnkPlayerFields_8006DE34 *fields = Fields(player);" + NL + "    return lbl_804F1834[fields->m_kind];"))
for n in ("CPa", "CPb", "CPc", "CPd", "CPe", "CPf"):
    REPL["t_" + n] = [NP, (CPDEF, EXTRA.replace(CPDEF, "") + EX2 + CPDEF), (S1, S1.replace("CharaParam(", n + "(")), (S2, S2.replace("CharaParam(", n + "("))]
FORMS2 = {
    "G1": "Fields(m_npc.get())->m_kind[lbl_804F1834].m_canHomingAttack",
    "G2": "(lbl_804F1834 + Fields(m_npc.get())->m_kind)->m_canHomingAttack",
    "G3": "lbl_804F1834[Fields(&*m_npc)->m_kind].m_canHomingAttack",
    "G4": "lbl_804F1834[reinterpret_cast<UnkPlayerFields_8006DE34 *>(m_npc.get())->m_kind].m_canHomingAttack",
}
for a, fa in FORMS2.items():
    REPL["u_" + a] = [NP, (S1, S1.replace("CharaParam(m_npc.get()).m_canHomingAttack", fa)), (S2, "horizontal < 70.0f && " + fa)]
EX3 = (body("CPg", "    return lbl_804F1834[(u32)Fields(player)->m_kind];") +
       body("CPh", "    return lbl_804F1834[(long)Fields(player)->m_kind];") +
       body("CPi", "    return lbl_804F1834[(unsigned long)Fields(player)->m_kind];") +
       body("CPj", "    return lbl_804F1834[+Fields(player)->m_kind];") +
       body("CPk", "    return lbl_804F1834[(int)(u32)Fields(player)->m_kind];") +
       body("CPl", "    return lbl_804F1834[Fields(reinterpret_cast<PlayerBase *>(reinterpret_cast<u32>(player)))->m_kind];"))
for n in ("CPg", "CPh", "CPi", "CPj", "CPk", "CPl"):
    REPL["t_" + n] = [NP, (CPDEF, EXTRA.replace(CPDEF, "") + EX3 + CPDEF), (S1, S1.replace("CharaParam(", n + "(")), (S2, S2.replace("CharaParam(", n + "("))]

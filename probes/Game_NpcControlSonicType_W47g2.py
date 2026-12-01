"""Wave 47 (g2): UpdateAttack's empty weak_ptr temporary (its address v34 is a value of its own
under opt_propagation off and is scheduled first; retail forms it last)."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
NL = chr(10)
DECL = "    WatchJump(const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader, float delay);" + NL
CALL = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);" + NL
REPL = {
    "defarg": [(DECL, "    WatchJump(const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader = weak_ptr<PlayerBase>(), float delay = 0.0f);" + NL),
               (CALL, "                new WatchJump(m_npc);" + NL)],
    "defarg_d": [(DECL, "    WatchJump(const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader = weak_ptr<PlayerBase>(), float delay = 0.0f);" + NL),
               (CALL, "                new WatchJump(m_npc, weak_ptr<PlayerBase>());" + NL)],
    "inl_new": [("void NpcSonicType::UpdateAttack(float dt) {" + NL, "inline void WatchAlong(const shared_ptr<Npc> &npc) {" + NL + "    new WatchJump(npc, weak_ptr<PlayerBase>(), 0.0f);" + NL + "}" + NL + NL + "void NpcSonicType::UpdateAttack(float dt) {" + NL),
                (CALL, "                WatchAlong(m_npc);" + NL)],
    "volatile_f": [(CALL, "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), (float)0);" + NL)],
}
REPL["prop_on"] = [("#pragma opt_propagation off" + NL, ""), ("#pragma opt_propagation reset" + NL, "")]

"""Wave 43: NpcSonicType::UpdateAttack - the WatchJump constructor's declared parameters (their
order and types steer the argument set-up, as Game/Coaster showed this wave). Copy propagation stays
off for the homing-attack checks."""
SCORE = ["UpdateAttack__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf",
         "UpdateWatch__Q233@unnamed@NpcControlSonicType_cpp@12NpcSonicTypeFf"]
D1 = "    WatchJump(const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader, float delay);\n"
D2 = "WatchJump::WatchJump(const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader, float delay)\n"
C1 = "                new WatchJump(m_npc, leader, delay);\n"
C2 = "                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);\n"
def sig(params, call1, call2):
    return [(D1, "    WatchJump(" + params + ");\n"), (D2, "WatchJump::WatchJump(" + params + ")\n"), (C1, call1), (C2, call2)]
REPL = {
    "base": [],
    "byval": sig("const shared_ptr<Npc> &npc, weak_ptr<PlayerBase> leader, float delay",
                 C1, C2),
    "float_first": sig("float delay, const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader",
                       "                new WatchJump(delay, m_npc, leader);\n",
                       "                new WatchJump(0.0f, m_npc, weak_ptr<PlayerBase>());\n"),
    "leader_first": sig("const weak_ptr<PlayerBase> &leader, const shared_ptr<Npc> &npc, float delay",
                        "                new WatchJump(leader, m_npc, delay);\n",
                        "                new WatchJump(weak_ptr<PlayerBase>(), m_npc, 0.0f);\n"),
    "float_mid": sig("const shared_ptr<Npc> &npc, float delay, const weak_ptr<PlayerBase> &leader",
                     "                new WatchJump(m_npc, delay, leader);\n",
                     "                new WatchJump(m_npc, 0.0f, weak_ptr<PlayerBase>());\n"),
    "double": sig("const shared_ptr<Npc> &npc, const weak_ptr<PlayerBase> &leader, double delay",
                  C1, C2),
}

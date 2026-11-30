"""Wave 45 (t1): UpdateAttack under propagation off: the empty weak_ptr as a named local instead
of a temporary (a local's address is formed where it is used)."""
ALTS = {
    "watch": ("""            if (vertical > 10.0f) {
                new WatchJump(m_npc, weak_ptr<PlayerBase>(), 0.0f);
            }
""", ["""            if (vertical > 10.0f) {
                weak_ptr<PlayerBase> none;
                new WatchJump(m_npc, none, 0.0f);
            }
""", """            if (vertical > 10.0f) {
                const weak_ptr<PlayerBase> none;
                new WatchJump(m_npc, none, 0.0f);
            }
""", """            if (vertical > 10.0f) {
                weak_ptr<PlayerBase> none = weak_ptr<PlayerBase>();
                new WatchJump(m_npc, none, 0.0f);
            }
"""]),
}

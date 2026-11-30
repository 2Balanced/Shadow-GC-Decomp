"""Wave 43: PsychoObjectControl::Tick (retail: total r31, this r30; GC/2.7 promotes this to r31).
In TPjsEventActionManager::FindScenes GC/2.7 promotes this when an inline function with a local is
expanded; here PushBack's loop local is the candidate."""
SCORE = ["Tick__37DevilDoomCtrlUnit_PsychoObjectControlFf"]
PB = """        PsychoObjectNode *tail;
        for (tail = *head; tail->m_next != 0; tail = tail->m_next) {
        }
        tail->m_next = node;
        node->m_prev = tail;
        node->m_next = 0;
"""
REPL = {
    "base": [],
    "pb_param": [(PB, """        PsychoObjectNode **link = head;
        while ((*link)->m_next != 0) {
            link = &(*link)->m_next;
        }
        (*link)->m_next = node;
        node->m_prev = *link;
        node->m_next = 0;
""")],
    "pb_while": [(PB, """        PsychoObjectNode *tail = *head;
        while (tail->m_next != 0) {
            tail = tail->m_next;
        }
        tail->m_next = node;
        node->m_prev = tail;
        node->m_next = 0;
""")],
    "pb_reuse_head": [(PB, """        while ((*head)->m_next != 0) {
            head = &(*head)->m_next;
        }
        (*head)->m_next = node;
        node->m_prev = *head;
        node->m_next = 0;
""")],
}

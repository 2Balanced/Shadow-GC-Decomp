"""Wave 45 (t1): fn_8005AFE4: the node assigned in the loop's test and the scalars declared at the
top (wave 44's collision-sweep levers)."""
ALTS = {
    "loop": ("""        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
            UnkColliContactNode_800587A0 *node = it.m_node;
            void *object = node->m_object;
""", ["""        UnkColliContactNode_800587A0 *node;
        void *object;
        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); (node = it.m_node) != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
            object = node->m_object;
""", """        void *object;
        UnkColliContactNode_800587A0 *node;
        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); (node = it.m_node) != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
            object = node->m_object;
""", """        UnkColliContactNode_800587A0 *node;
        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); (node = it.m_node) != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
            void *object = node->m_object;
""", """        void *object;
        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(contacts)); it.m_node != fn_8001EDEC(contacts); fn_80027374(&it, 0)) {
            UnkColliContactNode_800587A0 *node = it.m_node;
            object = node->m_object;
"""]),
    "mgr": ("            void *manager = fn_80021B08();\n", ["            manager = fn_80021B08();\n"]),
    "mgrdecl": ("    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n    UnkLineFilter_8005B5A0 filter;\n    if (attack->get() != 0 && !(*attack)->m_owner.expired()) {\n        filter.m_player = (*attack)->m_owner.lock()->field_0x54;\n    }\n    UnkColliContacts_8001EE04 *contacts = fn_80021FE4(fn_80020D40(), &line, 3, kind, LineFilter, &filter);\n",
                ["    void *manager;\n    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n    UnkLineFilter_8005B5A0 filter;\n    if (attack->get() != 0 && !(*attack)->m_owner.expired()) {\n        filter.m_player = (*attack)->m_owner.lock()->field_0x54;\n    }\n    UnkColliContacts_8001EE04 *contacts = fn_80021FE4(fn_80020D40(), &line, 3, kind, LineFilter, &filter);\n"]),
}
ALTS_MODE = "cross"

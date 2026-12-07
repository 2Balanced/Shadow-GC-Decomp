"""Wave 53 (agent G1): fn_8005A9D0's registers. Retail shares kind's register with the contact list
and keeps the object in r26: later webs of existing variables (the lever that closed
VehicleColliMove's Settle) for the list, the object and the manager."""
SCORE = ["fn_8005A9D0"]
C0 = "    UnkColliContacts_8001EE04 *contacts = fn_80021FE4(world, &line, 3, kind, LineFilter, &filter);\n"
REPL = {
    "base": [],
    # the manager fetched after the list
    "mgr_late": [("    void *manager = fn_80021B08();\n" + C0, C0 + "    void *manager = fn_80021B08();\n")],
    # the object declared at the top of the function, assigned in the loop
    "obj_top": [("    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n", "    void *object;\n    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n"),
                ("            void *object = node->m_object;\n", "            object = node->m_object;\n")],
    # world's variable reused for the object (a later web)
    "obj_world": [("            void *object = node->m_object;\n", "            void *&object = world;\n            object = node->m_object;\n")],
    # node at the top too
    "node_obj_top": [("    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n", "    UnkColliContactNode_800587A0 *node;\n    void *object;\n    UnkLine_80020A20 line;\n    fn_80020A20(&line, from, to);\n"),
                ("            UnkColliContactNode_800587A0 *node = it.m_node;\n            void *object = node->m_object;\n", "            node = it.m_node;\n            object = node->m_object;\n")],
}
TOP = "const boost::shared_ptr<CharaColliAttack> *attack, bool stop) {\n"
REPL["obj_top"][0] = (TOP, TOP + "    void *object;\n")
REPL["node_obj_top"][0] = (TOP, TOP + "    UnkColliContactNode_800587A0 *node;\n    void *object;\n")

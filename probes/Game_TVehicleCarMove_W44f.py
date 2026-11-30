"""Wave 44: TVehicleCarMove.cpp's Sweep, last 12 rows: retail has the loop's object in r31 and its
node in r30 (GC/2.7: node r31, object r30)."""
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
B = "                node = it.m_node;\n                object = node->m_object;\n"
TOPN = ("    void *object;\n    UnkColliContactNode_800587A0 *node;\n", "    void *object;\n")
LOOP = "            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); it.m_node != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n"
REPL = {
    "base": [],
    "obj_first": [(B, "                object = it.m_node->m_object;\n                node = it.m_node;\n")],
    "node_inner": [TOPN, (B, "                UnkColliContactNode_800587A0 *node = it.m_node;\n                object = node->m_object;\n")],
    "node_inner_objfirst": [TOPN, (B, "                object = it.m_node->m_object;\n                UnkColliContactNode_800587A0 *node = it.m_node;\n")],
    "node_const": [TOPN, (B, "                UnkColliContactNode_800587A0 *const node = it.m_node;\n                object = node->m_object;\n")],
    "node_ref": [TOPN, (B, "                UnkColliContactNode_800587A0 *const &node = it.m_node;\n                object = node->m_object;\n")],
    "cond": [(LOOP, "            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n"), (B, "                object = node->m_object;\n")],
    "obj_inner": [("    void *object;\n    UnkColliContactNode_800587A0 *node;\n", "    UnkColliContactNode_800587A0 *node;\n"), (B, "                node = it.m_node;\n                void *object = node->m_object;\n")],
    "both_inner_on": [("    void *object;\n    UnkColliContactNode_800587A0 *node;\n", ""), (B, "                void *object = it.m_node->m_object;\n                UnkColliContactNode_800587A0 *node = it.m_node;\n")],
}

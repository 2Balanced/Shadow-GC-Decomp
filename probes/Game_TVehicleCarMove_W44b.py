"""Wave 44: TVehicleCarMove.cpp's Sweep, the contact loop. Retail loads the iterator's node once, in
the loop's test, into the register the body uses (lwz r30,28(r1); cmplw r30,r3; bne body)."""
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
L = ("            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); it.m_node != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n                UnkColliContactNode_800587A0 *node = it.m_node;\n                void *object = node->m_object;\n                if (!IsSpecialSurface",)
def v(head, body):
    return [(L[0], head + body + "                if (!IsSpecialSurface")]
OBJ = "                void *object = node->m_object;\n"
REPL = {
    "base": [],
    "cond_assign": v("            UnkColliContactNode_800587A0 *node;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n", OBJ),
    "cond_assign_obj": v("            UnkColliContactNode_800587A0 *node;\n            void *object;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n", "                object = node->m_object;\n"),
    "cond_assign_objfirst": v("            void *object;\n            UnkColliContactNode_800587A0 *node;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n", "                object = node->m_object;\n"),
    "end_first": v("            UnkColliContactNode_800587A0 *node;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); fn_8001EDEC(hits) != (node = it.m_node);\n                 fn_80027374(&it, 0)) {\n", OBJ),
}

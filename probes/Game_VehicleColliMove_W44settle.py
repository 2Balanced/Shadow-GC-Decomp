"""Wave 44: VehicleColliMove.cpp's Settle with every scalar declared at the top (retail: world r31,
counter r30, the result pointer r29, AcceptHit's address r28, &filter r27, a hoisted address r26,
object and the inner node r25, hits and the inner object r24, clear r23)."""
import itertools
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
HEAD = "                                      float distance) {\n    void *world = fn_80020D40();\n    int i;\n"
MID = "    const UnkColliMoveFilter_80333AE4 *self = &filter;\n    void *object;\n    CollisionResultList *hits;\n    for (i = 3; i > 0; i--) {\n"
INNER = "        bool clear = true;\n        UnkColliContactNode_800587A0 *node;\n        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(&list)); (node = it.m_node) != fn_8001EDEC(&list);\n             fn_80027374(&it, 0)) {\n            void *object = node->m_object;\n"
DECL = {
    "world": "    void *world;\n", "i": "    int i;\n", "self": "    const UnkColliMoveFilter_80333AE4 *self;\n",
    "object": "    void *object;\n", "hits": "    CollisionResultList *hits;\n", "node": "    UnkColliContactNode_800587A0 *node;\n",
    "inner": "    void *touched;\n", "clear": "    bool clear;\n",
}
def top(names, inner_named=True):
    r = [(HEAD, "                                      float distance) {\n" + "".join(DECL[n] for n in names) + "    world = fn_80020D40();\n"),
         (MID, "    self = &filter;\n    for (i = 3; i > 0; i--) {\n")]
    body = INNER
    new = "        clear = true;\n" if "clear" in names else "        bool clear = true;\n"
    if "node" not in names:
        new += "        UnkColliContactNode_800587A0 *node;\n"
    new += "        for (UnkColliContactIter_8001EDFC it(fn_8001EE04(&list)); (node = it.m_node) != fn_8001EDEC(&list);\n             fn_80027374(&it, 0)) {\n"
    new += "            touched = node->m_object;\n" if "inner" in names else "            void *touched = node->m_object;\n"
    r.append((INNER, new))
    r.append(("            AssignVector(line.m_end, *fn_8001E9BC(object));\n", "            AssignVector(line.m_end, *fn_8001E9BC(touched));\n"))
    r.append(("            } else {\n                AssignVector(reinterpret_cast<Vec3f &>(point), fn_8040CDD0(fn_8001E9BC(object),\n                                                &fn_8040CDA8(fn_800266D4(object), lift)));\n                clear = false;",
              "            } else {\n                AssignVector(reinterpret_cast<Vec3f &>(point), fn_8040CDD0(fn_8001E9BC(touched),\n                                                &fn_8040CDA8(fn_800266D4(touched), lift)));\n                clear = false;"))
    return r
REPL = {"base": []}
sets = {
    "a": ["world", "i", "self", "object", "hits"],
    "b": ["world", "i", "self", "object", "node", "hits", "inner", "clear"],
    "c": ["world", "i", "self", "object", "hits", "node", "inner", "clear"],
    "d": ["world", "i", "self", "node", "object", "inner", "hits", "clear"],
    "e": ["world", "i", "self", "object", "hits", "clear"],
    "f": ["world", "i", "self", "object", "hits", "node"],
    "g": ["world", "i", "self", "node", "inner", "object", "hits", "clear"],
    "h": ["clear", "hits", "object", "self", "i", "world"],
    "k": ["i", "world", "self", "object", "hits"],
    "l": ["world", "self", "i", "object", "hits"],
}
for k, v in sets.items():
    REPL[k] = top(v)

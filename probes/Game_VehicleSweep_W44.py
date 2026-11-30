"""Wave 44: VehicleSweep.cpp's fn_801BFFD8 with the contact loop's node assigned in the loop's test
and declared at the top with the other scalars (what closed Game/TVehicleCarMove.cpp's Sweep).
Retail: previous r31, hit r30, again r29, the parameters r28-r23, world r21, hits r20, node r19,
object r18, &filter r17."""
import itertools
SCORE = ["fn_801BFFD8"]
TOP = "    const UnkSweepFilter_801BFF9C *self;\n    void *world;\n    CollisionResultList *hits;\n    CollisionResultList *previous;\n    bool hit;\n    bool again;\n"
DECL = {
    "self": "    const UnkSweepFilter_801BFF9C *self;\n", "world": "    void *world;\n", "hits": "    CollisionResultList *hits;\n",
    "previous": "    CollisionResultList *previous;\n", "hit": "    bool hit;\n", "again": "    bool again;\n",
    "node": "    UnkColliContactNode_800587A0 *node;\n", "object": "    void *object;\n",
}
LOOP = ("            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); it.m_node != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n                UnkColliContactNode_800587A0 *node = it.m_node;\n                void *object = node->m_object;\n",
        "            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n                object = node->m_object;\n")
def order(names):
    return [(TOP, "".join(DECL[n] for n in names)), LOOP]
REPL = {
    "base": [],
    "cond_keep": order(["self", "world", "hits", "previous", "hit", "again", "node", "object"]),
    "cond_no_first": order(["node", "object", "self", "world", "hits", "previous", "hit", "again"]),
    "g1": order(["previous", "hit", "again", "world", "hits", "node", "object", "self"]),
    "g2": order(["self", "object", "node", "hits", "world", "again", "hit", "previous"]),
    "g3": order(["object", "node", "hits", "previous", "hit", "again", "world", "self"]),
    "g4": order(["self", "world", "hits", "node", "object", "previous", "hit", "again"]),
    "g5": order(["world", "hits", "node", "object", "self", "previous", "hit", "again"]),
}
SELFIN = ("    self = &filter;\n", "    const UnkSweepFilter_801BFF9C *self = &filter;\n")
base8 = ["world", "hits", "node", "object", "previous", "hit", "again"]
REPL.update({
    "self_inplace": order(base8) + [SELFIN],
    "self_last": order(base8 + ["self"]),
    "self_1": order(base8[:1] + ["self"] + base8[1:]),
    "self_2": order(base8[:2] + ["self"] + base8[2:]),
    "self_3": order(base8[:3] + ["self"] + base8[3:]),
    "self_5": order(base8[:5] + ["self"] + base8[5:]),
    "self_6": order(base8[:6] + ["self"] + base8[6:]),
})

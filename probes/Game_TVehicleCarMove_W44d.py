"""Wave 44: TVehicleCarMove.cpp's Sweep, the scalar locals declared at the top in given orders
(retail: object r31, node r30, hits r29, previous r28, landed r27, touched r26, hit r25, again r24)."""
import itertools
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
DECL = {
    "object": "    void *object;\n",
    "node": "    UnkColliContactNode_800587A0 *node;\n",
    "hits": "    CollisionResultList *hits;\n",
    "previous": "    CollisionResultList *previous;\n",
    "landed": "    bool landed;\n",
    "touched": "    bool touched;\n",
    "hit": "    bool hit;\n",
    "again": "    bool again;\n",
    "world": "    void *world;\n",
}
STRIP = [
    ("    void *world = fn_80020D40();\n    UnkSphere_80021C04 sphere;", "    world = fn_80020D40();\n    UnkSphere_80021C04 sphere;"),
    ("    CollisionResultList *previous = 0;\n    Vec3f move;", "    previous = 0;\n    Vec3f move;"),
    ("    bool landed = false;\n    bool touched = false;\n    UnkCarSweepFilter_801B9ADC filter;", "    landed = false;\n    touched = false;\n    UnkCarSweepFilter_801B9ADC filter;"),
    ("    bool hit = false;\n    bool again;\n    CollisionResultList *hits;\n    do {", "    hit = false;\n    do {"),
    ("                UnkColliContactNode_800587A0 *node = it.m_node;\n                void *object = node->m_object;\n                if (!IsSpecialSurface", "                node = it.m_node;\n                object = node->m_object;\n                if (!IsSpecialSurface"),
]
HEAD = "                  float radius) {\n    void *world = fn_80020D40();\n"
def order(names):
    return STRIP[1:] + [(STRIP[0][0], STRIP[0][1])] + [("                  float radius) {\n    world = fn_80020D40();\n", "                  float radius) {\n" + "".join(DECL[n] for n in names) + "    world = fn_80020D40();\n")]
R = ["object", "node", "hits", "previous", "landed", "touched", "hit", "again"]
REPL = {
    "base": [],
    "retail_w_last": order(R + ["world"]),
    "retail_w_first": order(["world"] + R),
    "rev_w_last": order(R[::-1] + ["world"]),
    "rev_w_first": order(["world"] + R[::-1]),
    "decl_w_first": order(["world", "previous", "landed", "touched", "hit", "again", "hits", "node", "object"]),
}
R2 = ["node", "object", "hits", "previous", "landed", "touched", "hit", "again"]
REPL.update({
    "no_first": order(R2 + ["world"]),
    "no_first_wf": order(["world"] + R2),
    "world_2": order(R[:2] + ["world"] + R[2:]),
    "world_3": order(R[:3] + ["world"] + R[3:]),
    "world_4": order(R[:4] + ["world"] + R[4:]),
    "no_world_3": order(R2[:3] + ["world"] + R2[3:]),
    "no_world_4": order(R2[:4] + ["world"] + R2[4:]),
    "hits_first": order(["hits", "object", "node", "previous", "landed", "touched", "hit", "again", "world"]),
    "node_last": order(["object", "hits", "previous", "landed", "touched", "hit", "again", "node", "world"]),
    "obj_last": order(["node", "hits", "previous", "landed", "touched", "hit", "again", "object", "world"]),
})

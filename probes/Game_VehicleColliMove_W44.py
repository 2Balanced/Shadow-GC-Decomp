"""Wave 44: VehicleColliMove.cpp's Sweep with its scalar locals declared at the top in the order of
retail's registers (object r31, node r30, world r29, hits r28, previous r27, mode r26, attributes
r25, kind r24, onGround r23, again r22), which closed Game/TVehicleCarMove.cpp's Sweep."""
SCORE = ["Sweep__FP5Vec3fPQ27Vehicle12TVehicleBaseP5Vec3fP5Vec3fP15CollisionEffectP28UnkColliMoveContact_803334A4PC21UnkColliList_80095314i"]
DECL = {
    "object": "    void *object;\n", "node": "    UnkColliContactNode_800587A0 *node;\n", "world": "    void *world;\n",
    "hits": "    CollisionResultList *hits;\n", "previous": "    CollisionResultList *previous;\n", "mode": "    int mode;\n",
    "attributes": "    u32 attributes;\n", "kind": "    u32 kind;\n", "onGround": "    bool onGround;\n", "again": "    bool again;\n",
}
STRIP = [
    ("                  const UnkColliList_80095314 *ignore, int count) {\n    void *world = fn_80020D40();\n    CollisionResultList *previous = 0;\n",
     "                  const UnkColliList_80095314 *ignore, int count) {\n@TOP@    world = fn_80020D40();\n    previous = 0;\n"),
    ("    int mode = 1;\n    u32 attributes = 0;\n    u32 kind = 0;\n", "    mode = 1;\n    attributes = 0;\n    kind = 0;\n"),
    ("    bool onGround = false;\n    Vec3f groundPosition;\n    CollisionResultList *hits;\n    bool again;\n", "    onGround = false;\n    Vec3f groundPosition;\n"),
    ("            UnkColliContactNode_800587A0 *node;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node)", "            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node)"),
    ("                void *object = node->m_object;\n                Vec3f hitNormal;\n                fn_800091EC(&hitNormal, fn_800266D4(object));\n                if (fn_8040CF90(&hitNormal, &remain) <= 0.0f) {\n                    SubVector(",
     "                object = node->m_object;\n                Vec3f hitNormal;\n                fn_800091EC(&hitNormal, fn_800266D4(object));\n                if (fn_8040CF90(&hitNormal, &remain) <= 0.0f) {\n                    SubVector("),
]
def order(names):
    top = "".join(DECL[n] for n in names)
    return [(STRIP[0][0], STRIP[0][1].replace("@TOP@", top))] + STRIP[1:]
R = ["object", "node", "world", "hits", "previous", "mode", "attributes", "kind", "onGround", "again"]
SELF = [("    float grounds = 0.0f;\n    onGround = false;\n", "    float grounds = 0.0f;\n    const UnkColliMoveFilter_80333AE4 *self = &filter;\n    onGround = false;\n"),
        ("AcceptHit, &filter, 0);", "AcceptHit, self, 0);")]
SELF2 = [("    Vec3f groundPosition;\n    do {", "    Vec3f groundPosition;\n    const UnkColliMoveFilter_80333AE4 *self = &filter;\n    do {"),
        ("AcceptHit, &filter, 0);", "AcceptHit, self, 0);")]
REPL = {
    "base": [],
    "retail": order(R),
    "retail_self": order(R) + SELF,
    "retail_self2": order(R) + SELF2,
    "rev": order(R[::-1]),
}

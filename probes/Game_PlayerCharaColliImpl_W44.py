"""Wave 44: PlayerCharaColliImpl.cpp's sweep fn_800986F0 with its scalar locals declared at the top
in the order of retail's registers (the player r31, object r30, node r29, world r28, hits r27,
previous r26, onGround r25, again r24, stopped r23) and the player read once ahead of the contact
loop for the two places where retail uses that register (lwz r31,0(r17) ahead of the loop)."""
SCORE = ["fn_800986F0"]
DECL = {
    "self": "    PlayerBase *self;\n", "object": "    void *object;\n", "node": "    UnkColliContactNode_800587A0 *node;\n",
    "world": "    void *world;\n", "hits": "    CollisionResultList *hits;\n", "previous": "    CollisionResultList *previous;\n",
    "onGround": "    bool onGround;\n", "again": "    bool again;\n", "stopped": "    bool stopped;\n",
}
H = "                            UnkColliMoveContact_803334A4 *contact, int count) {\n    void *world = fn_80020D40();\n    CollisionResultList *previous = 0;\n"
def top(names, pre=True):
    r = [(H, "                            UnkColliMoveContact_803334A4 *contact, int count) {\n" + "".join(DECL[n] for n in names) + "    world = fn_80020D40();\n    previous = 0;\n"),
         ("    CollisionResultList *hits;\n    bool again;\n    bool onGround;\n    do {\n        again = false;\n        onGround = false;\n", "    do {\n        again = false;\n        onGround = false;\n"),
         ("            UnkColliContactNode_800587A0 *node;\n            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n                void *object = node->m_object;\n                bool stopped = false;\n",
          ("            self = player->px;\n" if pre else "") + "            for (UnkColliContactIter_8001EDFC it(fn_8001EE04(hits)); (node = it.m_node) != fn_8001EDEC(hits);\n                 fn_80027374(&it, 0)) {\n                object = node->m_object;\n                stopped = false;\n")]
    if pre:
        r += [("                if (fn_8040CF90(&hitNormal, &World(player->px)->m_velocity) <= 0.0f) {", "                if (fn_8040CF90(&hitNormal, &World(self)->m_velocity) <= 0.0f) {"),
              ("                if (PlayerCollisionEventCallback(player->px).IsSet()) {", "                if (PlayerCollisionEventCallback(self).IsSet()) {")]
    return r
R = ["self", "object", "node", "world", "hits", "previous", "onGround", "again", "stopped"]
FS = [("    float grounds = 0.0f;\n    Vec3f best;\n", "    float grounds = 0.0f;\n    const UnkPlayerColliFilter_80097E74 *filterPtr = &filter;\n    Vec3f best;\n"), ("AcceptHit, &filter, 0);", "AcceptHit, filterPtr, 0);")]
FS2 = [("    do {\n        again = false;\n        onGround = false;\n", "    const UnkPlayerColliFilter_80097E74 *filterPtr = &filter;\n    do {\n        again = false;\n        onGround = false;\n"), ("AcceptHit, &filter, 0);", "AcceptHit, filterPtr, 0);")]
REPL = {
    "base": [],
    "top": top(R),
    "top_nopre": top(R[1:], pre=False),
    "top_fs": top(R) + FS,
    "top_fs2": top(R) + FS2,
}

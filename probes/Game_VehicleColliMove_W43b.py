"""Wave 43: Settle - the kinds of the values that trade registers (retail: world r31, counter r30,
AcceptHit r28, filter pointer r27, object r25; GC/2.7: filter pointer r30, object r28, AcceptHit
r27, counter r25): loop forms, the object and the filter pointer through inline functions."""
import os
NL = chr(10)
src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "VehicleColliMove.cpp"), encoding="utf-8").read()
F = 'static UnkCopyVector3_800091EC Settle(const Vec3f &position, const Vec3f &direction,' + NL
i0 = src.index(F)
j0 = src.index(NL + '}' + NL, i0) + 3
B = src[i0:j0]
def v(pairs, pre=""):
    t = B
    for a, b in pairs:
        assert a in t, a
        t = t.replace(a, b, 1)
    return [(B, pre + t)]
FOR = "    for (i = 3; i > 0; i--) {\n"
OBJ = "            object = fn_8002735C(hits)->m_object;\n"
SELF = "    const UnkColliMoveFilter_80333AE4 *self = &filter;\n"
HELP = "inline const UnkColliMoveFilter_80333AE4 *FilterOf_(const UnkColliMoveFilter_80333AE4 &f) { return &f; }\ninline void *ObjectOf_(CollisionResultList *h) { return fn_8002735C(h)->m_object; }\n"
REPL = {
    "base": [],
    "obj_inl": v([(OBJ, "            object = ObjectOf_(hits);\n")], HELP),
    "self_inl": v([(SELF, "    const UnkColliMoveFilter_80333AE4 *self = FilterOf_(filter);\n")], HELP),
    "both_inl": v([(OBJ, "            object = ObjectOf_(hits);\n"), (SELF, "    const UnkColliMoveFilter_80333AE4 *self = FilterOf_(filter);\n")], HELP),
    "while": v([("    int i;\n", "    int i = 3;\n"), (FOR, "    while (i > 0) {\n")]),
    "noobj": v([("    void *object;\n", ""), (OBJ, ""), ("            if (fn_80097D0C(object) < distance) {\n", "            void *object = fn_8002735C(hits)->m_object;\n            if (fn_80097D0C(object) < distance) {\n")]),
    "self_after_loop_decl": v([(SELF, ""), ("        UnkHitList_800270CC list;\n", "        UnkHitList_800270CC list;\n        const UnkColliMoveFilter_80333AE4 *self = &filter;\n")]),
    "i_unsigned": v([("    int i;\n", "    u32 i;\n")]),
}
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]

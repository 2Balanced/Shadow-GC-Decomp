"""Wave 44 (g1): fn_800201D4, saved-register order (retail: shape r31, triangle r30, intersection
r29, sector/material r28).  Const local copies of the parameters (wave 40 lever) and declaration
orders."""
import os, re
SCORE = ["fn_800201D4"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "UnkCollisionQuery_80020D40.cpp"), encoding="utf-8").read()
_i = _src.index('extern "C" void fn_800201D4(CollisionQuery *query, RpIntersection *intersection, RpWorldSector *sector,\n                            RpCollisionTriangle *triangle, float distance) {')
_j = _src.index("/* The triangle pool's destructor. */", _i)
FN = _src[_i:_j]
HEAD = FN[:FN.index("    s32 index = 0;")]
BODY = FN[len(HEAD):]
SIG = HEAD[:HEAD.index("{") + 2]
SIGP = SIG.replace("RpIntersection *intersection", "RpIntersection *intersection_").replace("RpCollisionTriangle *triangle", "RpCollisionTriangle *triangle_").replace("RpWorldSector *sector", "RpWorldSector *sector_")
def mk(head, body=BODY):
    return [(FN, head + body)]
REPL = {
    "base": [],
    # const local copies, in retail's register order
    "c_shape_tri_int": mk(SIGP.replace("sector_", "sector") + "    RangeTriangle *shape;\n    RpCollisionTriangle *const triangle = triangle_;\n    RpIntersection *const intersection = intersection_;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n"),
    "c_tri_int_shape": mk(SIGP.replace("sector_", "sector") + "    RpCollisionTriangle *const triangle = triangle_;\n    RpIntersection *const intersection = intersection_;\n    RangeTriangle *shape;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n"),
    "c_int_only": mk(SIGP.replace("sector_", "sector").replace("triangle_", "triangle") + "    RangeTriangle *shape;\n    RpIntersection *const intersection = intersection_;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n"),
    "c_tri_only": mk(SIGP.replace("sector_", "sector").replace("intersection_", "intersection") + "    RangeTriangle *shape;\n    RpCollisionTriangle *const triangle = triangle_;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n"),
    "c_int_after_new": mk(SIGP.replace("sector_", "sector").replace("triangle_", "triangle") + "    RangeTriangle *shape;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n    RpIntersection *const intersection = intersection_;\n"),
    "mat_first": mk(SIG + "    void *material = TriangleMaterial(sector, triangle);\n    RangeTriangle *shape;\n    NEW_TRIANGLE(shape, triangle, material)\n"),
    "c_all": mk(SIGP + "    RangeTriangle *shape;\n    RpCollisionTriangle *const triangle = triangle_;\n    RpIntersection *const intersection = intersection_;\n    RpWorldSector *const sector = sector_;\n    void *material = TriangleMaterial(sector, triangle);\n    NEW_TRIANGLE(shape, triangle, material)\n"),
}

# Round 2: the stack.  Retail has `point` above `center` and the zero vector below every 12-byte
# temporary (so it is a temporary itself, made last).
_C = "    ColliVector center(ret::fn_800169F8(reinterpret_cast<Vec3f *>(&intersection->t.sphere.center)));\n    ColliVector point;\n"
_CS = "    ColliVector point;\n    ColliVector center(ret::fn_800169F8(reinterpret_cast<Vec3f *>(&intersection->t.sphere.center)));\n"
_Z = "        Vec3f zero(0.0f, 0.0f, 0.0f);\n"
_ZA = "type, index, 1, &zero);"
_OLD = _C in BODY and _Z in BODY and _ZA in BODY
B_PT = BODY.replace(_C, _CS) if _OLD else BODY
B_Z = BODY.replace(_Z, "").replace(_ZA, "type, index, 1, &(const Vec3f &)Vec3f(0.0f, 0.0f, 0.0f));")
B_PTZ = B_PT.replace(_Z, "").replace(_ZA, "type, index, 1, &(const Vec3f &)Vec3f(0.0f, 0.0f, 0.0f));")
REPL.update({
    "s_point_first": mk(HEAD, B_PT),
    "s_zero_temp": mk(HEAD, B_Z),
    "s_both": mk(HEAD, B_PTZ),
})

# Round 3: bisect.  The function cut short at several places, to see which part makes GC/2.7
# colour `intersection` ahead of `shape` (exploration only; the rows are meaningless).
_END = "    lbl_805EE04C = shape; lbl_805EE054 = intersection->type + triangle->index;\n}\n\n"
def cut(marker, before=True):
    k = B_PTZ.index(marker)
    if not before:
        k += len(marker)
    return mk(HEAD, B_PTZ[:k] + _END)
REPL.update({
    "k1": cut("    ColliVector point;\n"),
    "k2": cut("    s32 type;\n"),
    "k3": cut("    CollisionResult *result;\n"),
    "k4": cut("    if (distance < 0.0f && lbl_805EE048 != 0) {"),
    "k0": cut("    float u;\n"),
    "k00": cut("    s32 index = 0;\n"),
})

# Round 4: the last block (the only part that moves `intersection` to r31).
_L1 = "            hit->m_contact.m_distance = distance * intersection->t.sphere.radius;\n"
_L2 = "            hit->m_contact.field_0x10 = (distance - 1.0f) * intersection->t.sphere.radius;\n"
def sub(*pairs):
    b = B_PTZ
    for o, n in pairs:
        b = b.replace(o, n)
    return mk(HEAD, b)
REPL.update({
    "m_noisect": sub((_L1, _L1.replace("intersection->t.sphere.radius", "2.0f")), (_L2, _L2.replace("intersection->t.sphere.radius", "2.0f"))),
    "m_one": sub((_L2, "")),
    "m_two": sub((_L1, "")),
    "m_radius_local": sub((_L1, "            float radius = intersection->t.sphere.radius;\n            hit->m_contact.m_distance = distance * radius;\n"), (_L2, "            hit->m_contact.field_0x10 = (distance - 1.0f) * radius;\n")),
    "m_swap": sub((_L1, _L1.replace("distance * intersection->t.sphere.radius", "intersection->t.sphere.radius * distance")), (_L2, _L2.replace("(distance - 1.0f) * intersection->t.sphere.radius", "intersection->t.sphere.radius * (distance - 1.0f)"))),
    "m_nohit": sub(("            UnkColliHit *hit = result->m_hit;\n", ""), (_L1, _L1.replace("hit->", "result->m_hit->")), (_L2, _L2.replace("hit->", "result->m_hit->"))),
})

# Round 5 (after s_both was kept; FN is now the kept text).  The allocator trace (GC/2.7's
# simplifygraph replayed on its own interference graph) shows `intersection` one neighbour over
# the limit in the pass that pushes `triangle` and `shape`: 12 physical + 15 coalesced copies + 2.
# Variants that change the number of copies in the tail.
_T_HIT1 = "        UnkColliHit *hit;\n        NEW_HIT(hit, shape, &contact)\n        result = new CollisionResult(shape, hit, 0);\n"
assert FN.count(_T_HIT1) == 2
_FB = "            UnkColliHit *hit = result->m_hit;\n"
assert _FB in FN
def t(*pairs, pre=""):
    b = FN
    for o, n in pairs:
        assert o in b, o
        b = b.replace(o, n)
    return [(FN, pre + b)]
_NEWHIT_FN = '''inline UnkColliHit *NewHit_(RangeTriangle *shape, UnkColliContact_8001FF00 *contact) {
    UnkColliHit *hit;
    NEW_HIT(hit, shape, contact)
    return hit;
}

'''
_NEWRES_FN = '''inline CollisionResult *NewResult_(RangeTriangle *shape, UnkColliContact_8001FF00 *contact) {
    UnkColliHit *hit;
    NEW_HIT(hit, shape, contact)
    return new CollisionResult(shape, hit, 0);
}

'''
REPL.update({
    "t_onehit": t((_T_HIT1, "        NEW_HIT(hit, shape, &contact)\n        result = new CollisionResult(shape, hit, 0);\n"), ("    CollisionResult *result;\n", "    UnkColliHit *hit;\n    CollisionResult *result;\n"), (_FB, "            hit = result->m_hit;\n")),
    "t_onehit2": t((_T_HIT1, "        NEW_HIT(hit, shape, &contact)\n        result = new CollisionResult(shape, hit, 0);\n"), ("    CollisionResult *result;\n", "    CollisionResult *result;\n    UnkColliHit *hit;\n"), (_FB, "            hit = result->m_hit;\n")),
    "t_onehit3": t((_T_HIT1, "        NEW_HIT(hit, shape, &contact)\n        result = new CollisionResult(shape, hit, 0);\n"), ("    CollisionResult *result;\n", "    UnkColliHit *hit;\n    CollisionResult *result;\n"), (_FB, "            UnkColliHit *h = result->m_hit;\n"), ("            hit->m_contact.m_distance", "            h->m_contact.m_distance"), ("            hit->m_contact.field_0x10", "            h->m_contact.field_0x10")),
    "t_inlhit": t((_T_HIT1, "        UnkColliHit *hit = NewHit_(shape, &contact);\n        result = new CollisionResult(shape, hit, 0);\n"), pre=_NEWHIT_FN),
    "t_inlhit_direct": t((_T_HIT1, "        result = new CollisionResult(shape, NewHit_(shape, &contact), 0);\n"), pre=_NEWHIT_FN),
    "t_inlres": t((_T_HIT1, "        result = NewResult_(shape, &contact);\n"), pre=_NEWRES_FN),
    "t_resinit": t((_T_HIT1, "        UnkColliHit *hit;\n        NEW_HIT(hit, shape, &contact)\n        CollisionResult *r = new CollisionResult(shape, hit, 0);\n        result = r;\n")),
})

# Round 6: the copies that count are call results (MR vT, r3; MR var, vT: vT is coalesced into
# r3 but stays in its neighbours' degrees) and the address of the up vector (LIS; ADDI vT; MR r5, vT).
_UPDEF = "Vec3f lbl_80570C00(0.0f, 1.0f, 0.0f);\n"
_UPARG = "nearest - intersection->t.sphere.radius, &lbl_80570C00, type,"
assert _UPDEF in _src and _UPARG in FN
REPL.update({
    "u_const": [(_UPDEF, "extern const Vec3f lbl_80570C00;\nconst Vec3f lbl_80570C00(0.0f, 1.0f, 0.0f);\n")],
    "u_inl": [(FN, "inline const Vec3f *UpVector_() { return &lbl_80570C00; }\n\n" + FN.replace(_UPARG, _UPARG.replace("&lbl_80570C00", "UpVector_()")))],
    "u_local": [(FN, FN.replace("        UnkColliContact_8001FF00 contact;\n        fn_8001FF1C(&contact, (Vec3f *)&point, nearest, nearest - intersection->t.sphere.radius, &lbl_80570C00", "        const Vec3f *up = &lbl_80570C00;\n        UnkColliContact_8001FF00 contact;\n        fn_8001FF1C(&contact, (Vec3f *)&point, nearest, nearest - intersection->t.sphere.radius, up"))],
    "u_ref": [(FN, FN.replace(_UPARG, _UPARG.replace("&lbl_80570C00", "&(const Vec3f &)lbl_80570C00")))],
})

# Round 7: the float registers.  GC/2.7 colours the float nodes in descending index order (locals
# are numbered in reverse declaration order, temporaries after them), so retail's f9 for the
# negated depth means it is a local declared after px and py.
_P3 = "    float px = triangle->normal.x * -depth;\n    float py = triangle->normal.y * -depth;\n    float pz = triangle->normal.z * -depth;\n"
assert _P3 in FN
def f(new):
    return [(FN, FN.replace(_P3, new))]
REPL.update({
    "f_nd_after_pz": f("    float px;\n    float py;\n    float pz;\n    float nd = -depth;\n    px = triangle->normal.x * nd;\n    py = triangle->normal.y * nd;\n    pz = triangle->normal.z * nd;\n"),
    "f_nd_after_py": f("    float px;\n    float py;\n    float nd = -depth;\n    float pz;\n    px = triangle->normal.x * nd;\n    py = triangle->normal.y * nd;\n    pz = triangle->normal.z * nd;\n"),
    "f_nd_first": f("    float nd = -depth;\n    float px = triangle->normal.x * nd;\n    float py = triangle->normal.y * nd;\n    float pz = triangle->normal.z * nd;\n"),
})

# Round 8: CollisionResult::operator new out of line (not an inline wrapper round fn_80026518):
# the wrapper's return value is one more coalesced copy per new expression.
_NW = "inline void *CollisionResult::operator new(size_t size) {\n    return fn_80026518(size);\n}\n"
assert _NW in _src
REPL.update({
    "n_outofline": [(_NW, "")],
})

"""Wave 44 (g1), second table (after nw_out and c_hits of _W44.py were kept): spellings of the
hits that stand for the game's new expressions, per constructor."""
import os, re
SCORE = ["fn_800C5938"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "CharaColliManager.cpp"), encoding="utf-8").read()
REPL = {"base": []}
_RE3 = re.compile(r"( *)UnkColliHit_8002686C \*hit = \(UnkColliHit_8002686C \*\)fn_8001FC88\(0x48\);\n *hit = hit \? fn_8002686C\(hit, ([^;]*)\) : hit;\n")
print("3-arg sites", len(_RE3.findall(_src)))
def v(name, fmt):
    REPL[name] = [(_src, _RE3.sub(lambda m: fmt.replace("@I", m.group(1)).replace("@A", m.group(2)), _src))]
v("s2_mem", "@Ivoid *memory = fn_8001FC88(0x48);\n@IUnkColliHit_8002686C *hit = memory ? fn_8002686C((UnkColliHit_8002686C *)memory, @A) : (UnkColliHit_8002686C *)memory;\n")
v("s3_assign", "@IUnkColliHit_8002686C *hit;\n@Ihit = (hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48)) ? fn_8002686C(hit, @A) : hit;\n")
v("s5_zero", "@IUnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n@Ihit = hit ? fn_8002686C(hit, @A) : 0;\n")
v("s6_if", "@IUnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n@Iif (hit) {\n@I    hit = fn_8002686C(hit, @A);\n@I}\n")
v("s7_two", "@IUnkColliHit_8002686C *memory = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n@IUnkColliHit_8002686C *hit = memory ? fn_8002686C(memory, @A) : memory;\n")
v("s8_neq", "@IUnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n@Ihit = hit != 0 ? fn_8002686C(hit, @A) : hit;\n")

# Round 2: the 3-argument hits through an inline function (its local is created when the call is
# expanded, so it is numbered apart from the declared locals).
_ANCH2 = "namespace SonicteamUSA {\nnamespace System {\nnamespace Collision {\n\n/* CollisionResult (class name from the RTTI"
_I_IF = "inline UnkColliHit_8002686C *NewHit_(SonicteamUSA::System::Range::RangeBase *shape, const UnkColliContact_8001FF00 *contact) {\n    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n    if (hit) {\n        hit = fn_8002686C(hit, shape, contact);\n    }\n    return hit;\n}\n\n"
_I_COND = "inline UnkColliHit_8002686C *NewHit_(SonicteamUSA::System::Range::RangeBase *shape, const UnkColliContact_8001FF00 *contact) {\n    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n    return hit ? fn_8002686C(hit, shape, contact) : hit;\n}\n\n"
def vi(name, pre, fmt):
    t = _RE3.sub(lambda m: fmt.replace("@I", m.group(1)).replace("@A", m.group(2)), _src)
    REPL[name] = [(_src, t.replace(_ANCH2, pre + _ANCH2))]
vi("i_if", _I_IF, "@IUnkColliHit_8002686C *hit = NewHit_(@A);\n")
vi("i_cond", _I_COND, "@IUnkColliHit_8002686C *hit = NewHit_(@A);\n")

# Round 3: fn_800C5938's kind as u32 (BitTable::Get takes u32: the int parameter was converted
# into a copy that GC/2.7 keeps in a register of its own).
_K = "CollisionResult *fn_800C5938(Manager *manager, const UnkDebugLine_80020A20 *line, int kind, bool collect,"
if _K in _src:
    REPL["k_u32"] = [(_K, _K.replace("int kind", "u32 kind"))]

# Round 4: fn_800C5938 (u32 kind kept): retail has i r27 above nearestShape r26, and the result's
# new expression r21 above the hit r20.
_HN = "            UnkColliHit_8002686C *hit = NewHit_(nearestShape, &nearestContact);\n"
_NS = "    SonicteamUSA::System::Range::RangeBase *nearestShape = 0;\n"
_FOR = "    UnkDebugLine_80020A20 segment(*line);\n    for (int i = 0; i < manager->m_count; i++) {"
_HMAC = "            UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n            if (hit) {\n                hit = fn_8002686C(hit, nearestShape, &nearestContact);\n            }\n"
_HCOND = "            UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n            hit = hit ? fn_8002686C(hit, nearestShape, &nearestContact) : hit;\n"
if _HN in _src and _NS in _src and _FOR in _src:
    _FORI = _FOR.replace("for (int i = 0;", "for (i = 0;")
    REPL["q_hmac"] = [(_HN, _HMAC)]
    REPL["q_hcond"] = [(_HN, _HCOND)]
    REPL["q_i_before_ns"] = [(_NS, "    int i;\n" + _NS), (_FOR, _FORI)]
    REPL["q_i_first"] = [("    CollisionResult *result = 0;\n    boost::shared_ptr<CharaColliBase> nearest;\n" + _NS, "    int i;\n    CollisionResult *result = 0;\n    boost::shared_ptr<CharaColliBase> nearest;\n" + _NS), (_FOR, _FORI)]
    REPL["q_i_before_ns_hmac"] = [(_NS, "    int i;\n" + _NS), (_FOR, _FORI), (_HN, _HMAC)]
    REPL["q_ns_late"] = [(_NS, ""), ("    UnkDebugLine_80020A20 segment(*line);\n", "    UnkDebugLine_80020A20 segment(*line);\n    SonicteamUSA::System::Range::RangeBase *nearestShape;\n    nearestShape = 0;\n")]

# Round 5 (i before nearestShape kept): the hit r20 / result temporary r21 of fn_800C5938's first
# branch.  Retail's colouring order there is temporary, hit, collider.
_RN = "            result = new CollisionResult(nearest, nearestShape, hit, 0);\n"
_COLL = "            CharaColliBase *collider = colliderRef.lock().get();\n            it++;\n            if (!collider->field_0x2A) {\n                continue;\n            }\n            if (collect) {\n                UnkColliContact_8001FF00 contact;\n                fn_8001FF00(&contact);\n                SonicteamUSA::System::Range::RangeBase *shape = collider->vf_0x60(&segment,"
if _HN in _src and _RN in _src:
    REPL["r_hmac"] = [(_HN, _HMAC)]
    REPL["r_direct"] = [(_HN + _RN, "            result = new CollisionResult(nearest, nearestShape, NewHit_(nearestShape, &nearestContact), 0);\n")]
    REPL["r_local"] = [(_HN + _RN, _HN + "            CollisionResult *made = new CollisionResult(nearest, nearestShape, hit, 0);\n            result = made;\n")]
    REPL["r_hit_top"] = [(_HN, _HMAC.replace("UnkColliHit_8002686C *hit = ", "hit = ")), (_NS, "    UnkColliHit_8002686C *hit;\n" + _NS)]
    REPL["r_hit_top2"] = [(_HN, _HMAC.replace("UnkColliHit_8002686C *hit = ", "hit = ")), ("    CollisionResult *result = 0;\n", "    UnkColliHit_8002686C *hit;\n    CollisionResult *result = 0;\n")]
    REPL["r_coll_named"] = [("            CharaColliBase *collider = colliderRef.lock().get();\n            it++;\n            if (!collider->field_0x2A) {\n                continue;\n            }\n            if (collect) {\n                UnkColliContact_8001FF00 contact;", "            CharaColliBase *collider;\n            collider = colliderRef.lock().get();\n            it++;\n            if (!collider->field_0x2A) {\n                continue;\n            }\n            if (collect) {\n                UnkColliContact_8001FF00 contact;")]
if _HN in _src and _RN in _src:
    REPL["r_combo"] = REPL["r_hit_top"] + REPL["r_coll_named"]
    REPL["r_combo2"] = REPL["r_hit_top2"] + REPL["r_coll_named"]
    REPL["r_combo3"] = REPL["r_hmac"] + REPL["r_coll_named"]

# Round 6: which of collider, hit and the result's temporary is numbered highest (GC/2.7 numbers
# declared locals in reverse declaration order, above them the value temporaries of statements
# with cleanup in reverse order of appearance, above those the locals of expanded inline calls).
_PRES = "inline CollisionResult *NewResult_(boost::shared_ptr<CharaColliBase> &collider, SonicteamUSA::System::Range::RangeBase *shape, UnkColliHit_8002686C *hit) {\n    return new CollisionResult(collider, shape, hit, 0);\n}\n\n"
_ANCH3 = "/* Whether a sphere meets a collider. */"
_ANCH4 = "CollisionResult *fn_800C5938(Manager *manager,"
_i4 = _src.index(_ANCH4)
_c4 = _src.rfind("/*", 0, _i4)
_HEADC = _src[_c4:_i4 + len(_ANCH4)]
if _HN in _src and _RN in _src:
    REPL["z_inlres"] = [(_HEADC, _PRES + _HEADC), (_RN, "            result = NewResult_(nearest, nearestShape, hit);\n")]
    REPL["z_inlres_hmac"] = [(_HEADC, _PRES + _HEADC), (_HN + _RN, _HMAC + "            result = NewResult_(nearest, nearestShape, hit);\n")]
    REPL["z_inlres_both"] = [(_HEADC, _PRES + _HEADC), (_HN + _RN, _HMAC + "            result = NewResult_(nearest, nearestShape, hit);\n"), ("            result = new CollisionResult(nearest, nearestShape, 0, 0);\n", "            result = NewResult_(nearest, nearestShape, 0);\n")]

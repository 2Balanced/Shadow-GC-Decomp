"""Wave 44 (g1): CollisionResult::operator new out of line (0x80026518), not an inline wrapper round
a C-named function.  The wrapper's return value is one more coalesced copy in every new expression,
and GC/2.7's register colouring counts coalesced copies in its neighbours' degrees (the lever that
closed fn_800201D4 of Game/UnkCollisionQuery_80020D40)."""
SCORE = ["fn_800C4DE0", "fn_800C5478", "fn_800C5938", "fn_800C5D74", "fn_800C6C80"]
_W = "    static void *operator new(u32 size) {\n        return fn_80026518(size);\n    }\n"
REPL = {
    "base": [],
    "nw_out": [(_W, "    static void *operator new(size_t size);\n")],
}

# Round 2 (nw_out kept).  fn_800C4DE0: retail colours result r19, shape r18, the temporary's flag
# r17; here shape r19, flag r18, result r17.  The trace shows `result` pushed one pass early: it
# needs one more neighbour, which a real new expression for the list would give (its own copy of
# the allocation).  The pools' operator new functions have C names in several units, so the extra
# copy is spelled out.
import os
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "CharaColliManager.cpp"), encoding="utf-8").read()
_LIST = "                        CollisionResultList *list = (CollisionResultList *)fn_8001FADC(0x1C);\n                        if (list) {\n                            list = fn_800270CC(list);\n                        }\n                        results = list;\n"
print("list sites", _src.count(_LIST))
_LIST_A = "                        void *memory = fn_8001FADC(0x1C);\n                        CollisionResultList *list = (CollisionResultList *)memory;\n                        if (list) {\n                            list = fn_800270CC(list);\n                        }\n                        results = list;\n"
_LIST_B = "                        CollisionResultList *memory = (CollisionResultList *)fn_8001FADC(0x1C);\n                        CollisionResultList *list = memory;\n                        if (memory) {\n                            list = fn_800270CC(memory);\n                        }\n                        results = list;\n"
_LIST_C = "                        results = new (UnkListPool_()) CollisionResultList;\n"
_PRE_C = "struct UnkListPool_ {};\ninline void *operator new(size_t size, UnkListPool_) { return fn_8001FADC(size); }\n"
REPL.update({
    "l_a": [(_LIST, _LIST_A)] * _src.count(_LIST),
    "l_b": [(_LIST, _LIST_B)] * _src.count(_LIST),
})

# Round 3: the allocation through an inline wrapper (one more copy of the result, the count a real
# new expression with an out-of-line operator new has) for the list, the hit, or both.
_ANCH = "/* The collider of a result, and the character of a collider (inline functions of the game, first\n"
_WL = "inline void *AllocList_(u32 size) {\n    return fn_8001FADC(size);\n}\n"
_WH = "inline void *AllocHit_(u32 size) {\n    return fn_8001FC88(size);\n}\n"
_nl = _src.count("(CollisionResultList *)fn_8001FADC(0x1C)")
_nh = _src.count("(UnkColliHit_8002686C *)fn_8001FC88(0x48)")
_RL = [("(CollisionResultList *)fn_8001FADC(0x1C)", "(CollisionResultList *)AllocList_(0x1C)")] * _nl
_RH = [("(UnkColliHit_8002686C *)fn_8001FC88(0x48)", "(UnkColliHit_8002686C *)AllocHit_(0x48)")] * _nh
_ANCH2 = "namespace SonicteamUSA {\nnamespace System {\nnamespace Collision {\n\n/* CollisionResult (class name from the RTTI"
assert _ANCH2 in _src
REPL.update({
    "w_list": [(_ANCH2, _WL + "\n" + _ANCH2)] + _RL,
    "w_hit": [(_ANCH2, _WH + "\n" + _ANCH2)] + _RH,
    "w_both": [(_ANCH2, _WL + _WH + "\n" + _ANCH2)] + _RL + _RH,
})

# Round 4: a new expression of a plain struct through an inline operator new (the list's memory),
# then the C-named constructor.
_PN = "struct UnkListPool_ {};\nstruct UnkListMemory_ { u8 b[0x1C]; };\ninline void *operator new(size_t size, UnkListPool_) { return fn_8001FADC(size); }\n"
_RLN = [("(CollisionResultList *)fn_8001FADC(0x1C)", "(CollisionResultList *)new (UnkListPool_()) UnkListMemory_")] * _nl
_PN2 = "struct UnkListMemory_ { u8 b[0x1C]; static void *operator new(size_t size); };\n"
_RLN2 = [("(CollisionResultList *)fn_8001FADC(0x1C)", "(CollisionResultList *)new UnkListMemory_")] * _nl
_PI = "inline CollisionResultList *AsList_(void *p) { return (CollisionResultList *)p; }\n"
REPL.update({
    "pn_list": [(_ANCH2, _PN + "\n" + _ANCH2)] + _RLN,
    "pn2_list": [(_ANCH2, _PN2 + "\n" + _ANCH2)] + _RLN2,
})

# Round 5: one more call-result copy in the range of `result`: the attack's expired test through an
# inline function or a named bool.
_EX = "if (!fn_80053538(&attack) && attack.lock().get()) {"
_nx = _src.count(_EX)
_PEX = "inline bool Expired_(const boost::weak_ptr<CharaColliAttack> *p) { return fn_80053538(p); }\n"
_PEX2 = "inline bool Expired_(const boost::weak_ptr<CharaColliAttack> &p) { return fn_80053538(&p); }\n"
REPL.update({
    "x_inl": [(_ANCH2, _PEX + "\n" + _ANCH2)] + [(_EX, "if (!Expired_(&attack) && attack.lock().get()) {")] * _nx,
    "x_inlref": [(_ANCH2, _PEX2 + "\n" + _ANCH2)] + [(_EX, "if (!Expired_(attack) && attack.lock().get()) {")] * _nx,
    "x_get": [(_EX, "CharaColliAttack *attacker;\n if (!fn_80053538(&attack) && (attacker = attack.lock().get()) != 0) {")] * _nx,
})

# Round 6: the hit as the value of an expression (a real new expression's value is a compiler
# temporary numbered above every declared local, and `result` already is one: GC/2.7 pushes
# equal-degree nodes in index order, so retail's order needs the hit's index above the result's).
_H1 = "                    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n                    if (hit) {\n                        hit = fn_800267B0(hit, shape, &contact, fn_8040CF2C(move));\n                    }\n"
(REPL.update if _H1 in _src else (lambda d: None))({
    "h_cond": [(_H1, "                    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n                    hit = hit ? fn_800267B0(hit, shape, &contact, fn_8040CF2C(move)) : hit;\n")],
    "h_cond0": [(_H1, "                    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n                    hit = hit ? fn_800267B0(hit, shape, &contact, fn_8040CF2C(move)) : 0;\n")],
    "h_inl": [(_ANCH2, "inline UnkColliHit_8002686C *NewHit_(SonicteamUSA::System::Range::RangeBase *shape, const UnkColliContact_8001FF00 *contact, float move) {\n    UnkColliHit_8002686C *hit = (UnkColliHit_8002686C *)fn_8001FC88(0x48);\n    if (hit) {\n        hit = fn_800267B0(hit, shape, contact, move);\n    }\n    return hit;\n}\n\n" + _ANCH2), (_H1, "                    UnkColliHit_8002686C *hit = NewHit_(shape, &contact, fn_8040CF2C(move));\n")],
    "h_decl_late": [(_H1, _H1.replace("UnkColliHit_8002686C *hit = ", "hit = ")), ("                SonicteamUSA::System::Range::RangeBase *shape;\n                if (still) {\n                    shape = collider->vf_0x68(sphere, &contact, filter, filterArg);", "                UnkColliHit_8002686C *hit;\n                SonicteamUSA::System::Range::RangeBase *shape;\n                if (still) {\n                    shape = collider->vf_0x68(sphere, &contact, filter, filterArg);")],
})

# Round 7: every hit and every list as the conditional a new expression lowers to
# (p = allocate(); p = p ? construct(p, ...) : p).
import re
def _cond_all(text, hits=True, lists=True):
    if hits:
        text = re.sub(r"if \(hit\) \{\n\s*hit = (fn_800267B0|fn_8002686C)\((hit, [^;]*)\);\n\s*\}\n",
                      lambda m: "hit = hit ? %s(%s) : hit;\n" % (m.group(1), m.group(2)), text)
    if lists:
        text = re.sub(r"if \(list\) \{\n\s*list = fn_800270CC\(list\);\n\s*\}\n", "list = list ? fn_800270CC(list) : list;\n", text)
    return text
_marker = _src[:200]
REPL.update({
    "c_hits": [(_src, _cond_all(_src, True, False))],
    "c_lists": [(_src, _cond_all(_src, False, True))],
    "c_both": [(_src, _cond_all(_src, True, True))],
})

"""Wave 47 (g1, applied): fn_800C5938 with the first hit written as a real new expression (colouring
simulator: the hit's value must be numbered between the first result's new-expression temporary
and the collider, which is where a new expression's value goes)."""
SCORE = ["fn_800C5938"]
N = chr(10)
OLD = "            UnkColliHit_8002686C *hit = NewHit_(nearestShape, &nearestContact);"
S = "struct UnkColliHit_8002686C {" + N
M = (S + "    static void *operator new(u32 size);" + N +
     "    UnkColliHit_8002686C(SonicteamUSA::System::Range::RangeBase *shape, const UnkColliContact_8001FF00 *contact);" + N)
REPL = {"new_hit": [(OLD, "            UnkColliHit_8002686C *hit = new UnkColliHit_8002686C(nearestShape, &nearestContact);")]}
HDR = {"new_hit": {"Game/RangeBase.h": [(S, M)]}}

"""Wave 47 (g1): fn_800C5938 with the hit as a real new expression (colouring simulator: the hit's
index must lie between the first result's new-expression temporary and the collider)."""
SCORE = ["fn_800C5938"]
N = chr(10)
A = "inline UnkColliHit_8002686C *NewHit_("
H = ("struct HitNew_ : public UnkColliHit_8002686C {" + N +
     "    static void *operator new(u32 size);" + N +
     "    HitNew_(SonicteamUSA::System::Range::RangeBase *shape, const UnkColliContact_8001FF00 *contact);" + N +
     "};" + N)
OLD = "            UnkColliHit_8002686C *hit = NewHit_(nearestShape, &nearestContact);"
REPL = {
    "new_hit": [(A, H + A), (OLD, "            UnkColliHit_8002686C *hit = new HitNew_(nearestShape, &nearestContact);")],
    "new_hit_inl": [(A, H + A), (OLD, "            result = new CollisionResult(nearest, nearestShape, new HitNew_(nearestShape, &nearestContact), 0);" + N + "            if (0) {")],
}

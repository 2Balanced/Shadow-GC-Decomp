"""Wave 44: TVehicleCarMove.cpp's Sweep after the declarations at the top: where previous is
cleared (retail: ahead of the sphere's constructor call) and how &filter reaches fn_80021934
(retail forms it ahead of &sphere and &move)."""
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
P = [("    world = fn_80020D40();\n    UnkSphere_80021C04 sphere;\n    fn_80021C04(&sphere, position, radius);\n    previous = 0;\n",
      "    world = fn_80020D40();\n    previous = 0;\n    UnkSphere_80021C04 sphere;\n    fn_80021C04(&sphere, position, radius);\n")]
CALL = "        hits = fn_80021934(world, &sphere, &move, 3, 1, previous, AcceptHit, &filter, 0);\n"
SELF = [("    hit = false;\n    do {\n        again = false;\n        Vec3f start;", "    hit = false;\n    const UnkCarSweepFilter_801B9ADC *self = &filter;\n    do {\n        again = false;\n        Vec3f start;"),
        (CALL, "        hits = fn_80021934(world, &sphere, &move, 3, 1, previous, AcceptHit, self, 0);\n")]
SELFTOP = [("    void *world;\n    world = fn_80020D40();", "    void *world;\n    const UnkCarSweepFilter_801B9ADC *self;\n    world = fn_80020D40();"),
           ("    hit = false;\n    do {\n        again = false;\n        Vec3f start;", "    hit = false;\n    self = &filter;\n    do {\n        again = false;\n        Vec3f start;"),
           (CALL, "        hits = fn_80021934(world, &sphere, &move, 3, 1, previous, AcceptHit, self, 0);\n")]
SELFTOP1 = [("    void *object;\n    UnkColliContactNode_800587A0 *node;", "    const UnkCarSweepFilter_801B9ADC *self;\n    void *object;\n    UnkColliContactNode_800587A0 *node;")] + SELFTOP[1:]
VOID = [(CALL, "        hits = fn_80021934(world, &sphere, &move, 3, 1, previous, AcceptHit, (const UnkCarSweepFilter_801B9ADC *)(void *)&filter, 0);\n")]
REPL = {
    "base": [],
    "prev": P,
    "self": SELF,
    "prev_self": P + SELF,
    "prev_selftop": P + SELFTOP,
    "prev_selftop1": P + SELFTOP1,
    "prev_void": P + VOID,
}

"""Wave 44: VehicleSweep.cpp's fn_801BFFD8, the filter's pointer (retail: r17, below the loop's
node r19 and object r18; the top order world, hits, self, node, object, previous, hit, again gives
it r19). pprobe/shapesearch REPL variants."""
SCORE = ["fn_801BFFD8"]
TOP = "    void *world;\n    CollisionResultList *hits;\n    const UnkSweepFilter_801BFF9C *self;\n    UnkColliContactNode_800587A0 *node;\n    void *object;\n    CollisionResultList *previous;\n    bool hit;\n    bool again;\n"
NOSELF = TOP.replace("    const UnkSweepFilter_801BFF9C *self;\n", "")
SET = "    hit = false;\n    self = &filter;\n    do {\n        again = false;\n"
CALL = "AcceptHit, self, 0);"
REPL = {
    "base": [],
    "direct": [(TOP, NOSELF), (SET, "    hit = false;\n    do {\n        again = false;\n"), (CALL, "AcceptHit, &filter, 0);")],
    "inloop": [(SET, "    hit = false;\n    do {\n        self = &filter;\n        again = false;\n")],
    "inloop_decl": [(TOP, NOSELF), (SET, "    hit = false;\n    do {\n        const UnkSweepFilter_801BFF9C *self = &filter;\n        again = false;\n")],
    "before_hit": [(SET, "    self = &filter;\n    hit = false;\n    do {\n        again = false;\n")],
    "after_filter": [(SET, "    hit = false;\n    do {\n        again = false;\n"), ("    UnkSweepFilter_801BFF9C filter;\n    filter.m_mask = mask;\n", "    UnkSweepFilter_801BFF9C filter;\n    self = &filter;\n    filter.m_mask = mask;\n")],
    "after_mask": [(SET, "    hit = false;\n    do {\n        again = false;\n"), ("    UnkSweepFilter_801BFF9C filter;\n    filter.m_mask = mask;\n", "    UnkSweepFilter_801BFF9C filter;\n    filter.m_mask = mask;\n    self = &filter;\n")],
    "void_self": [(TOP, TOP.replace("const UnkSweepFilter_801BFF9C *self", "const void *self")), (CALL, "AcceptHit, (const UnkSweepFilter_801BFF9C *)self, 0);")],
    "nonconst": [(TOP, TOP.replace("const UnkSweepFilter_801BFF9C *self", "UnkSweepFilter_801BFF9C *self"))],
    "ref": [(TOP, NOSELF), (SET, "    hit = false;\n    const UnkSweepFilter_801BFF9C &self = filter;\n    do {\n        again = false;\n"), (CALL, "AcceptHit, &self, 0);")],
}

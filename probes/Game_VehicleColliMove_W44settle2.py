"""Wave 44: VehicleColliMove.cpp's Settle after the declarations at the top: the filter's pointer
(retail r27, below the counter r30 and AcceptHit's address r28)."""
SCORE = ["Settle__FRC5Vec3fRC5Vec3ff"]
TOP = "    void *world;\n    int i;\n    const UnkColliMoveFilter_80333AE4 *self;\n    void *object;\n"
NOSELF = "    void *world;\n    int i;\n    void *object;\n"
SET = "    self = &filter;\n    for (i = 3; i > 0; i--) {\n"
REPL = {
    "base": [],
    "direct": [(TOP, NOSELF), (SET, "    for (i = 3; i > 0; i--) {\n"), ("AcceptHit, self, &list);", "AcceptHit, &filter, &list);"), ("AcceptHit, self);", "AcceptHit, &filter);")],
    "inplace": [(TOP, NOSELF), (SET, "    const UnkColliMoveFilter_80333AE4 *self = &filter;\n    for (i = 3; i > 0; i--) {\n")],
    "inloop": [(TOP, NOSELF), (SET, "    for (i = 3; i > 0; i--) {\n        const UnkColliMoveFilter_80333AE4 *self = &filter;\n")],
    "self_last": [(TOP, NOSELF), ("    bool clear;\n    world = fn_80020D40();", "    bool clear;\n    const UnkColliMoveFilter_80333AE4 *self;\n    world = fn_80020D40();")],
    "early": [(SET, "    for (i = 3; i > 0; i--) {\n"), ("    filter.m_mask = 0x3A93;\n    UnkCopyVector3_800091EC point;", "    filter.m_mask = 0x3A93;\n    self = &filter;\n    UnkCopyVector3_800091EC point;")],
    "forinit": [(SET, "    for (i = 3, self = &filter; i > 0; i--) {\n")],
    "forinit2": [(SET, "    for (self = &filter, i = 3; i > 0; i--) {\n")],
    "i_init": [("    int i;\n    const UnkColliMoveFilter_80333AE4 *self;", "    int i = 3;\n    const UnkColliMoveFilter_80333AE4 *self;"), (SET, "    self = &filter;\n    for (; i > 0; i--) {\n")],
}

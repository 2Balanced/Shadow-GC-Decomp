"""Wave 44: TVehicleCarMove.cpp's Sweep. Retail constructs the filter after the ground normal (its
constructor is the fifth call), so the filter is declared behind the flags."""
SCORE = ["Sweep__FPQ27Vehicle12TVehicleBaseUlP5Vec3fP5Vec3fbPQ25boost19weak_ptr<8CharInfo>iPUlP5Vec3fP5Vec3ff"]
A = ("    void *world = fn_80020D40();\n    UnkCarSweepFilter_801B9ADC filter;\n    UnkSphere_80021C04 sphere;\n",
     "    void *world = fn_80020D40();\n    UnkSphere_80021C04 sphere;\n")
def at(anchor):
    return [A, (anchor, anchor + "    UnkCarSweepFilter_801B9ADC filter;\n")]
T = "    bool touched = false;\n    filter.m_mask = mask;\n"
REPL = {
    "base": [],
    "after_touched": [A, (T, "    bool touched = false;\n    UnkCarSweepFilter_801B9ADC filter;\n    filter.m_mask = mask;\n")],
    "after_ground": [A, ("    fn_800091EC(&groundNormal, &lbl_805E07A0);\n    bool landed = false;\n", "    fn_800091EC(&groundNormal, &lbl_805E07A0);\n    UnkCarSweepFilter_801B9ADC filter;\n    bool landed = false;\n")],
    "after_landed": [A, ("    bool landed = false;\n    bool touched = false;\n    filter.m_mask", "    bool landed = false;\n    UnkCarSweepFilter_801B9ADC filter;\n    bool touched = false;\n    filter.m_mask")],
}

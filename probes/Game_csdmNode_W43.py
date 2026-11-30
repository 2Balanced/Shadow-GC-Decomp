"""Wave 43: ApplyLink's MakePatternFrame call (retail loads the two integers before the float, which
GC/2.7 does when the callee is declared with the float last) without renaming the function."""
SCORE = ["ApplyLink__Q34Chao3CSD5CNodeFRQ23std71__tree_iterator<Q23std46pair<Cl,Q34Chao3CSD24RCPtr<Q34Chao3CSD5CNode>>>",
         "fn_8036AD14"]
OLD = "m_pattern->OverridePattern(MakePatternFrame(frac, index, pattern));"
CAST = "m_pattern->OverridePattern(((float (*)(s32, s32, float))MakePatternFrame)(index, pattern, frac));"
CAST2 = "m_pattern->OverridePattern(((float (*)(s32, s32, float))&MakePatternFrame)(index, pattern, frac));"
REF = "m_pattern->OverridePattern(((float (&)(s32, s32, float))MakePatternFrame)(index, pattern, frac));"
HDR = {
    "cast": {"Game/CsdScene.h": [(OLD, CAST)]},
    "cast_amp": {"Game/CsdScene.h": [(OLD, CAST2)]},
    "cast_ref": {"Game/CsdScene.h": [(OLD, REF)]},
}
REPL = {"base": []}

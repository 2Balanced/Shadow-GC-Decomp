"""Wave 43 (k2): which parameter order of MakePatternFrame (0x8035C770) the inlined copy in
EvaluateTrack supports. The callee's registers fix only "two integers in r3/r4, a float in f1"; the
name and order were this project's inference (csdLoader.cpp). Scored: EvaluateTrack (the call is
expanded there under -inline auto) and the out-of-line copy itself.

Result (run against the float-first source): EvaluateTrack 0 rows under all three orders, and the
callee 0 rows under the float-last name too (Game_csdLoader_W43K2b.py), so neither discriminates;
Game/csdmNode.cpp's ApplyLink does (it loads r3, r4, f1). float_last is what the source keeps
(symbol renamed to MakePatternFrame__Q24Chao3CSDFllf), so these anchors are gone now."""
EVAL = "EvaluateTrack__Q24Chao3CSDFffPQ34Chao3CSD6CValuePCQ34Chao3CSD6STracklPl"
SCORE = [EVAL, ("MakePatternFrame__Q24Chao3CSDFfll", "MakePatternFrame__Q24Chao3CSDFfll")]
DEF_OLD = "float MakePatternFrame(float frac, s32 index, s32 pattern) {"
CALL_OLD = "r.m_float = MakePatternFrame(t, (s32)k0->m_value.m_float, (s32)k1->m_value.m_float);"
REPL = {
    "base": [],
    "float_last": [(DEF_OLD, "float MakePatternFrame(s32 index, s32 pattern, float frac) {"),
                   (CALL_OLD, "r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);")],
    "float_mid": [(DEF_OLD, "float MakePatternFrame(s32 index, float frac, s32 pattern) {"),
                  (CALL_OLD, "r.m_float = MakePatternFrame((s32)k0->m_value.m_float, t, (s32)k1->m_value.m_float);")],
}

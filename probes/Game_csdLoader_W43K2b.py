"""Wave 43 (k2): the out-of-line MakePatternFrame itself under the float-last order (scored against
retail's 0x8035C770 under the new mangled name); see Game_csdLoader_W43K2.py."""
SCORE = [("MakePatternFrame__Q24Chao3CSDFfll", "MakePatternFrame__Q24Chao3CSDFllf")]
DEF_OLD = "float MakePatternFrame(float frac, s32 index, s32 pattern) {"
CALL_OLD = "r.m_float = MakePatternFrame(t, (s32)k0->m_value.m_float, (s32)k1->m_value.m_float);"
REPL = {
    "float_last": [(DEF_OLD, "float MakePatternFrame(s32 index, s32 pattern, float frac) {"),
                   (CALL_OLD, "r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);")],
}

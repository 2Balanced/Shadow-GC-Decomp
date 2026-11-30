"""Wave 45 (t1): vfDisp_0x64 with this read through a one-expression inline (kind 4 in the
wave 44 colouring order: inline results before named locals)."""
SYM = "vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"
SCORE = [SYM]
SYMBOLS = {SYM: "void EggShadowAndroid::vfDisp_0x64() {"}
XTRA = {SYM: """inline EggShadowAndroid *EsaSelf_(EggShadowAndroid *p) { return p; }
inline Enemy *EsaEnemy_(EggShadowAndroid *p) { return p->m_enemy; }
"""}
BASE = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
"""
S = BASE.replace("m_enemy", "self->m_enemy").replace("    m_render", "    self->m_render")
B = {}
B["self_first"] = "    EggShadowAndroid *self = EsaSelf_(this);\n" + S
B["self_after_loader"] = S.replace("    void *model", "    EggShadowAndroid *self = EsaSelf_(this);\n    void *model")
B["self_after_model"] = S.replace("    void *motion", "    EggShadowAndroid *self = EsaSelf_(this);\n    void *motion")
B["self_block"] = "    EggShadowAndroid *self = EsaSelf_(this);\n    {\n" + S + "    }\n"
B["enemy_getter"] = BASE.replace("m_enemy->", "EsaEnemy_(this)->")
B["enemy_getter1"] = BASE.replace("loader, m_enemy->", "loader, EsaEnemy_(this)->")
B["enemy_getter2"] = BASE.replace("(m_enemy->", "(EsaEnemy_(this)->")
B["self_render_only"] = "    EggShadowAndroid *self = EsaSelf_(this);\n" + BASE.replace("    m_render", "    self->m_render").replace("(m_enemy", "(self->m_enemy")
BODIES = {SYM: B}

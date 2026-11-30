"""Wave 46 (g1): vfDisp_0x64. alloctrace: this has 27 neighbours (all pushed in the first pass, so
coloured last); two more defined after the model's last use (inline results copied into argument
registers) would set it aside."""
SCORE = ["vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"]
NL = chr(10)
F = "void EggShadowAndroid::vfDisp_0x64() {"
H = ("static inline boost::shared_ptr<EnemyRender> &RenderOf(EggShadowAndroid *a) {" + NL + "    return a->m_render;" + NL + "}" + NL +
     "static inline int SlotOf(EggShadowAndroid *a) {" + NL + "    return a->m_enemy->m_motionBase;" + NL + "}" + NL)
L2 = "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);"
REPL = {
    "render": [(F, H + F), (L2, "    RenderOf(this) = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);")],
    "slot2": [(F, H + F), (L2, "    m_render = fn_802CDB08(SlotOf(this), MotionTable(lbl_805F8670, 1), model, motion);")],
    "both": [(F, H + F), (L2, "    RenderOf(this) = fn_802CDB08(SlotOf(this), MotionTable(lbl_805F8670, 1), model, motion);")],
}
HF = "static inline CharacterFileManager *Files() {" + NL + "    return fn_80078C88();" + NL + "}" + NL
L1 = "fn_80078C88()->GetHandle(0xC)"
REPL.update({
    "files": [(F, HF + F), (L1, "Files()->GetHandle(0xC)")],
    "files_render": [(F, HF + H + F), (L1, "Files()->GetHandle(0xC)"), (L2, "    RenderOf(this) = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);")],
})
LM = "    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), \"SHADOW.MTP\");"
REPL.update({
    "handle": [(LM, "    int handle = fn_80078C88()->GetHandle(0xC);" + NL + "    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");")],
    "handle_files": [(F, HF + F), (LM, "    CharacterFileManager *files = Files();" + NL + "    void *motion = fn_8001258C(loader, files->GetHandle(0xC), \"SHADOW.MTP\");")],
    "handle_name": [(LM, "    int handle = fn_80078C88()->GetHandle(0xC);" + NL + "    const char *name = \"SHADOW.MTP\";" + NL + "    void *motion = fn_8001258C(loader, handle, name);")],
})
for t in ("u32", "s32", "long", "unsigned", "u16", "s16"):
    REPL["handle_" + t] = [(LM, "    " + t + " handle = fn_80078C88()->GetHandle(0xC);" + NL + "    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");")]
REPL["handle_model_s32"] = REPL["handle"] + [("    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);", "    void *model = fn_80012684(loader, (int)m_enemy->m_motionBase, 5);")]
REPL["handle_loader2"] = REPL["handle"] + [("    void *loader = fn_800122D4();", "    void *loader;" + NL + "    loader = fn_800122D4();")]
REPL["handle_slot2"] = REPL["handle"] + [(L2, "    int slot = m_enemy->m_motionBase;" + NL + "    m_render = fn_802CDB08(slot, MotionTable(lbl_805F8670, 1), model, motion);")]
REPL["handle_table"] = REPL["handle"] + [(L2, "    const EnemyMotionEntry *entries = lbl_805F8670;" + NL + "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(entries, 1), model, motion);")]
REPL["handle_count"] = REPL["handle"] + [(L2, "    s32 count = 1;" + NL + "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, count), model, motion);")]
REPL["handle_motion_cast"] = REPL["handle"] + [("    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");", "    void *motion = (void *)fn_8001258C(loader, handle, \"SHADOW.MTP\");")]
REPL["handle_this"] = REPL["handle"] + [(L2, "    this->m_render = fn_802CDB08(this->m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);")]
LL = "    void *loader = fn_800122D4();" + NL
LMO = "    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);" + NL
HL = "static inline void *Loader() {" + NL + "    return fn_800122D4();" + NL + "}" + NL
HMO = "static inline void *Motion(void *loader, int handle) {" + NL + "    return fn_8001258C(loader, handle, \"SHADOW.MTP\");" + NL + "}" + NL
REPL.update({
    "h_first": [(LL + LMO + LM, "    int handle;" + NL + LL + LMO + "    handle = fn_80078C88()->GetHandle(0xC);" + NL + "    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");")],
    "h_alldecl": [(LL + LMO + LM, "    void *loader;" + NL + "    void *model;" + NL + "    int handle;" + NL + "    void *motion;" + NL + "    loader = fn_800122D4();" + NL + "    model = fn_80012684(loader, m_enemy->m_motionBase, 5);" + NL + "    handle = fn_80078C88()->GetHandle(0xC);" + NL + "    motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");")],
    "h_cref": [(LM, "    const s32 &handle = fn_80078C88()->GetHandle(0xC);" + NL + "    void *motion = fn_8001258C(loader, handle, \"SHADOW.MTP\");")],
    "h_loaderinl": REPL["handle"] + [(F, HL + F), (LL, "    void *loader = Loader();" + NL)],
    "h_motioninl": [(F, HMO + F), (LM, "    int handle = fn_80078C88()->GetHandle(0xC);" + NL + "    void *motion = Motion(loader, handle);")],
})
END = "void EggShadowAndroid::vfDisp_0x08() {"
for p in ("opt_common_subs", "opt_dead_assignments", "opt_lifetimes", "opt_loop_invariants", "opt_strength_reduction"):
    REPL["handle_" + p] = [(F, "#pragma " + p + " off" + NL + F), (END, "#pragma " + p + " reset" + NL + END)] + REPL["handle"]
REPL["handle_pa"] = [(F, "#pragma opt_pointer_analysis on" + NL + F), (END, "#pragma opt_pointer_analysis reset" + NL + END)] + REPL["handle"]
D3 = "void *fn_8001258C(void *loader, int handle, const char *name);"
D2 = "void *fn_80012684(void *loader, int slot, int kind);"
H = REPL["handle_u32"]
REPL.update({
    "hm_int": H + [(D3, "int fn_8001258C(void *loader, int handle, const char *name);"), ("    void *motion = fn_8001258C(", "    void *motion = (void *)fn_8001258C(")],
    "hm_u8": H + [(D3, "u8 *fn_8001258C(void *loader, int handle, const char *name);")],
    "hmo_int": H + [(D2, "int fn_80012684(void *loader, int slot, int kind);"), ("    void *model = fn_80012684(", "    void *model = (void *)fn_80012684(")],
    "hboth_int": H + [(D3, "int fn_8001258C(void *loader, int handle, const char *name);"), ("    void *motion = fn_8001258C(", "    void *motion = (void *)fn_8001258C("), (D2, "int fn_80012684(void *loader, int slot, int kind);"), ("    void *model = fn_80012684(", "    void *model = (void *)fn_80012684(")],
    "hm_cast_void": H + [("    void *motion = fn_8001258C(", "    void *motion = (void *)(u8 *)fn_8001258C(")],
})

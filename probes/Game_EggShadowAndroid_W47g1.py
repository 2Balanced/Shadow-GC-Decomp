"""Wave 47 (g1): vfDisp_0x64; this needs 29 neighbours (alloctrace)."""
SCORE = ["vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"]
N = chr(13) + chr(10)
F = "void EggShadowAndroid::vfDisp_0x64() {"
old = '    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");'
HDL = (old, '    int handle = fn_80078C88()->GetHandle(0xC);' + N + '    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");')
L2 = "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);"
END = "void EggShadowAndroid::vfDisp_0x08() {"
REPL = {
    "base": [],
    "named_res": [HDL, (L2, "    boost::shared_ptr<EnemyRender> render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);" + N + "    m_render = render;")],
    "named_res0": [(L2, "    boost::shared_ptr<EnemyRender> render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);" + N + "    m_render = render;")],
    "prop_off": [HDL, (F, "#pragma opt_propagation off" + N + F), (END, "#pragma opt_propagation reset" + N + END)],
}
HN = "static inline const char *MotionFile() {" + N + "    return \"SHADOW.MTP\";" + N + "}" + N
HE = "static inline const EnemyMotionEntry *Entries() {" + N + "    return lbl_805F8670;" + N + "}" + N
LM2 = '    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");'
REPL.update({
    "name_inl": [HDL, (F, HN + F), (LM2, '    void *motion = fn_8001258C(loader, handle, MotionFile());')],
    "name_inl0": [(F, HN + F), (old, '    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), MotionFile());')],
    "ent_inl": [HDL, (F, HE + F), (L2, "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(Entries(), 1), model, motion);")],
    "both_inl": [HDL, (F, HN + HE + F), (LM2, '    void *motion = fn_8001258C(loader, handle, MotionFile());'), (L2, "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(Entries(), 1), model, motion);")],
})
PO = [(F, "#pragma opt_propagation off" + N + F), (END, "#pragma opt_propagation reset" + N + END)]
CT = "struct MotionTable : public EnemyMotionTable {"
REPL.update({
    "po_nohdl": PO,
    "po_cse": [HDL] + PO + [(F, "#pragma opt_common_subs off" + N + F), (END, "#pragma opt_common_subs reset" + N + END)],
    "po_sched": [HDL] + PO + [(F, "#pragma scheduling off" + N + F), (END, "#pragma scheduling reset" + N + END)],
    "po_named_inl": [HDL, (F, HN + F), (LM2, '    void *motion = fn_8001258C(loader, handle, MotionFile());')] + PO,
    "po_tbl_first": [HDL] + PO + [(L2, "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);".replace("model, motion", "model, motion"))],
})
HR = "static inline Enemy *EnemyOf(EnemyReferer *r) {" + N + "    return r->m_enemy;" + N + "}" + N
HS = "static inline s32 MotionBaseOf(Enemy *e) {" + N + "    return e->m_motionBase;" + N + "}" + N
LMO = "    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);"
REPL.update({
    "e1": [(F, HR + F), (LMO, "    void *model = fn_80012684(loader, EnemyOf(this)->m_motionBase, 5);"), (L2, L2.replace("m_enemy->", "EnemyOf(this)->"))],
    "e1h": [HDL, (F, HR + F), (LMO, "    void *model = fn_80012684(loader, EnemyOf(this)->m_motionBase, 5);"), (L2, L2.replace("m_enemy->", "EnemyOf(this)->"))],
    "e2h": [HDL, (F, HR + F), (LMO, "    void *model = fn_80012684(loader, EnemyOf(this)->m_motionBase, 5);")],
    "e3h": [HDL, (F, HR + F), (L2, L2.replace("m_enemy->", "EnemyOf(this)->"))],
    "s1h": [HDL, (F, HS + F), (LMO, "    void *model = fn_80012684(loader, MotionBaseOf(m_enemy), 5);"), (L2, L2.replace("m_enemy->m_motionBase", "MotionBaseOf(m_enemy)"))],
    "s1": [(F, HS + F), (LMO, "    void *model = fn_80012684(loader, MotionBaseOf(m_enemy), 5);"), (L2, L2.replace("m_enemy->m_motionBase", "MotionBaseOf(m_enemy)"))],
})
HA = ("    /* 0x0 */ Enemy *m_enemy;" + chr(10) + "    /* 0x4 */ u8 field_0x4;" + chr(10) + "};")
HDR = {}
for k, uses in (("g1", 2), ("g1h", 2), ("g2h", 1), ("g3h", 3)):
    r = [(F, F)]
    if k.endswith("h"): r.append(HDL)
    if uses in (1, 2): r.append((LMO, "    void *model = fn_80012684(loader, GetEnemy_()->m_motionBase, 5);"))
    if uses in (2, 3): r.append((L2, L2.replace("m_enemy->", "GetEnemy_()->")))
    REPL[k] = r
    HDR[k] = {"Game/Enemy.h": [(HA, "    Enemy *GetEnemy_() { return m_enemy; }" + chr(10) + HA)]}

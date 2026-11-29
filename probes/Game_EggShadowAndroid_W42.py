"""Wave 42: EggShadowAndroid::vfDisp_0x64 (retail: this r31, loader r30, model r29) with copy
propagation off and the call set-up spelled in other ways."""
SCORE = ["vfDisp_0x64__Q216EggShadowAndroid16EggShadowAndroidFv"]
F = "void EggShadowAndroid::vfDisp_0x64() {"
E = "void EggShadowAndroid::vfDisp_0x08() {"
P = [(F, "#pragma opt_propagation off\n" + F), (E, "#pragma opt_propagation reset\n" + E)]
B = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
"""
REPL = {
  "p": P,
  "p_nomotion": P + [(B, """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model,
                           fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP"));
""")],
  "p_handle": P + [(B, """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    u32 handle = fn_80078C88()->GetHandle(0xC);
    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");
    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);
""")],
}
H = """    void *loader = fn_800122D4();
    void *model = fn_80012684(loader, m_enemy->m_motionBase, 5);
    u32 handle = fn_80078C88()->GetHandle(0xC);
    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");
"""
CALLT = "    m_render = fn_802CDB08(m_enemy->m_motionBase, table, model, motion);\n"
REPL.update({
  "p_h_local_ctor": P + [(B, H + "    MotionTable table(lbl_805F8670, 1);\n" + CALLT)],
  "p_h_local_assign": P + [(B, H + "    EnemyMotionTable table;\n    table.entries = lbl_805F8670;\n    table.count = 1;\n" + CALLT)],
  "p_h_local_agg": P + [(B, H + "    EnemyMotionTable table = {lbl_805F8670, 1};\n" + CALLT)],
  "p_h_int": P + [(B, H.replace("u32 handle", "int handle"))],
  "p_h_ref": P + [(B, H + "    const EnemyMotionTable &table = MotionTable(lbl_805F8670, 1);\n" + CALLT)],
})
def selfv(h, decl="    EggShadowAndroid *const self = this;\n", prag=False):
    body = decl + h.replace("m_enemy->", "self->m_enemy->") + "    self->m_render = fn_802CDB08(self->m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n"
    return (P if prag else []) + [(B, body)]
REPL.update({
  "np_handle": [(B, H + "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n")],
  "np_cself": selfv(B.split("    m_render")[0].replace("fn_80078C88()->GetHandle(0xC)", "fn_80078C88()->GetHandle(0xC)")),
  "np_cself_h": selfv(H),
  "p_cself_h": selfv(H, prag=True),
  "np_cself_both": selfv(H, decl="    EggShadowAndroid *const self = this;\n"),
})
def indent(t):
    return "".join("    " + l + "\n" for l in t.rstrip("\n").split("\n"))
REPL.update({
  "np_block": [(B, "    {\n" + indent(B) + "    }\n")],
  "np_block_h": [(B, "    {\n" + indent(H + "    m_render = fn_802CDB08(m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n") + "    }\n")],
  "np_block_cself": [(B, "    EggShadowAndroid *const self = this;\n    {\n" + indent(H.replace("m_enemy->", "self->m_enemy->") + "    self->m_render = fn_802CDB08(self->m_enemy->m_motionBase, MotionTable(lbl_805F8670, 1), model, motion);\n") + "    }\n")],
})
ASG = "    table.entries = lbl_805F8670;\n    table.count = 1;\n"
REPL.update({
  "p_tfirst_assign": P + [(B, "    EnemyMotionTable table;\n" + H + ASG + CALLT)],
  "p_tlast_assign": P + [(B, H.replace("    void *motion", "    EnemyMotionTable table;\n    void *motion") + ASG + CALLT)],
  "p_tmid_assign": P + [(B, H.replace("    u32 handle", "    EnemyMotionTable table;\n    u32 handle") + ASG + CALLT)],
  "p_t2_assign": P + [(B, H.replace("    void *model", "    EnemyMotionTable table;\n    void *model") + ASG + CALLT)],
})
MK = "inline EnemyMotionTable MakeTable_(const EnemyMotionEntry *e, s32 c) {\n    EnemyMotionTable t;\n    t.entries = e;\n    t.count = c;\n    return t;\n}\n"
MK2 = "inline const EnemyMotionTable &TableRef_(const EnemyMotionTable &t) {\n    return t;\n}\n"
REPL.update({
  "p_h_make": [(F, "#pragma opt_propagation off\n" + MK + F), (E, "#pragma opt_propagation reset\n" + E), (B, H + "    m_render = fn_802CDB08(m_enemy->m_motionBase, MakeTable_(lbl_805F8670, 1), model, motion);\n")],
  "p_h_tref": [(F, "#pragma opt_propagation off\n" + MK2 + F), (E, "#pragma opt_propagation reset\n" + E), (B, H + "    m_render = fn_802CDB08(m_enemy->m_motionBase, TableRef_(MotionTable(lbl_805F8670, 1)), model, motion);\n")],
})

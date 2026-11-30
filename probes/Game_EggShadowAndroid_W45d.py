"""Wave 45 (t1): vfDisp_0x64 under opt_propagation off with the handle in a local (wave 42's
4 rows: the table temporary's address formed early): spellings of the table and the handle."""
ALTS = {
    "handle": ('    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");\n',
               ['    s32 handle = fn_80078C88()->GetHandle(0xC);\n    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");\n',
                '    u32 handle = fn_80078C88()->GetHandle(0xC);\n    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");\n',
                '    int handle = fn_80078C88()->GetHandle(0xC);\n    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");\n']),
    "table": ("MotionTable(lbl_805F8670, 1)",
              ["MotionTable(&lbl_805F8670[0], 1)", "MotionTable(lbl_805F8670, (s32)1)",
               "(const EnemyMotionTable &)MotionTable(lbl_805F8670, 1)"]),
    "render": ("    m_render = fn_802CDB08(m_enemy->m_motionBase,",
               ["    m_render = fn_802CDB08((int)m_enemy->m_motionBase,"]),
}
ALTS_MODE = "cross"

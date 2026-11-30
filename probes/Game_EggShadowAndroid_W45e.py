"""Wave 45 (t1): vfDisp_0x64 under opt_propagation off with the handle in a local: the motion
table temporary built without an inline constructor body (whose this is copied without
propagation)."""
CTOR = """    MotionTable(const EnemyMotionEntry *e, s32 c) {
        entries = e;
        count = c;
    }
"""
ALTS = {
    "handle": ('    void *motion = fn_8001258C(loader, fn_80078C88()->GetHandle(0xC), "SHADOW.MTP");\n',
               ['    s32 handle = fn_80078C88()->GetHandle(0xC);\n    void *motion = fn_8001258C(loader, handle, "SHADOW.MTP");\n']),
    "ctor": (CTOR, [CTOR.replace("entries = e;\n        count = c;", "this->entries = e;\n        this->count = c;"),
                    CTOR.replace("        entries = e;\n        count = c;\n", "        Set(e, c);\n") + "    void Set(const EnemyMotionEntry *e, s32 c) { entries = e; count = c; }\n",
                    CTOR.replace("        entries = e;\n        count = c;\n", "        count = c;\n        entries = e;\n"),
                    ]),
    "call": ("MotionTable(lbl_805F8670, 1)",
             ["EsaTable_(lbl_805F8670, 1)", "(const EnemyMotionTable &)EsaTable_(lbl_805F8670, 1)"]),
    "deftab": ("/* Three floats copied as a plain struct (not original). */\n",
               ["inline EnemyMotionTable EsaTable_(const EnemyMotionEntry *e, s32 c) {\n    EnemyMotionTable t;\n    t.entries = e;\n    t.count = c;\n    return t;\n}\n/* Three floats copied as a plain struct (not original). */\n"]),
}
ALTS_MODE = "cross"

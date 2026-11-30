"""Wave 43: UnkEventModel::Show - retail keeps `shown` (r27) apart from the world (r30); GC/2.7 puts
the world in shown's register while shown is about to be overwritten (one saved register less)."""
SCORE = ["Show__22UnkEventModel_80170A9CFv"]
SRC = open("src/Game/PjsEventActionScene.cpp", encoding="utf-8").read()
s = SRC.index("bool UnkEventModel_80170A9C::Show() {\n")
e = SRC.index("\n}\n", s) + 3
FN = SRC[s:e]
MC = """inline void MoveClump(RpClump *clump, void *world) {
    void *current = fn_8046256C(clump);
    if (current != world) {
        if (current != 0) {
            fn_804623EC(current, clump);
        }
        fn_804622FC(world, clump);
    }
}
"""
L1 = "        RpClump *partClump = m_parts[i].m_clump;\n        if (partClump != 0) {\n            MoveClump(partClump, fn_8003A840()->GetWorld(m_layer));\n"
B1 = "    if (clump != 0) {\n        MoveClump(clump, fn_8003A840()->GetWorld(m_layer));\n"
REPL = {
    "base": [],
    "world_local": [(L1, "        RpClump *partClump = m_parts[i].m_clump;\n        if (partClump != 0) {\n            void *world = fn_8003A840()->GetWorld(m_layer);\n            MoveClump(partClump, world);\n")],
    "world_local_both": [(L1, "        RpClump *partClump = m_parts[i].m_clump;\n        if (partClump != 0) {\n            void *world = fn_8003A840()->GetWorld(m_layer);\n            MoveClump(partClump, world);\n"),
                         (B1, "    if (clump != 0) {\n        void *world = fn_8003A840()->GetWorld(m_layer);\n        MoveClump(clump, world);\n")],
    "shown_after": [("    bool shown = false;\n    m_visible = 1;\n    RpClump *clump = m_clump;\n", "    m_visible = 1;\n    RpClump *clump = m_clump;\n    bool shown = false;\n")],
    "shown_decl_late": [("    bool shown = false;\n    m_visible = 1;\n    RpClump *clump = m_clump;\n", "    bool shown;\n    m_visible = 1;\n    RpClump *clump = m_clump;\n    shown = false;\n")],
    "mc_world_first": [(MC, MC.replace("inline void MoveClump(RpClump *clump, void *world) {", "inline void MoveClump(void *world, RpClump *clump) {")),
                       (L1, L1.replace("MoveClump(partClump, fn_8003A840()->GetWorld(m_layer));", "MoveClump(fn_8003A840()->GetWorld(m_layer), partClump);")),
                       (B1, B1.replace("MoveClump(clump, fn_8003A840()->GetWorld(m_layer));", "MoveClump(fn_8003A840()->GetWorld(m_layer), clump);"))],
    "mc_nolocal": [(MC, """inline void MoveClump(RpClump *clump, void *world) {
    if (fn_8046256C(clump) != world) {
        if (fn_8046256C(clump) != 0) {
            fn_804623EC(fn_8046256C(clump), clump);
        }
        fn_804622FC(world, clump);
    }
}
""")],
    "int_shown": [("    bool shown = false;\n", "    int shown = false;\n")],
    "u8_shown": [("    bool shown = false;\n", "    u8 shown = false;\n")],
}

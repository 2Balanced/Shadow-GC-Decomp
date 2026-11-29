"""Wave 42: EffBelt::Impl::Update - count r29 / i r28 in retail; scopes and blocks."""
SCORE = ["Update__Q34Test7EffBelt4ImplFv"]
OLD = """    s32 count = m_ring.m_count;
    if (count == 0) {
        return true;
    }
    BeltPoint *point = m_ring.Get(0);
    point->m_alpha = 0.0f;
    int i;
    for (i = 1; i < count; i++) {
        point = m_ring.Get(i);
        point->m_alpha = (int)alpha;
    }
    int fade = 0;
    for (i = count - 1; i >= count - 9; i--) {
        point = m_ring.Get(i);
        point->m_alpha = fade;
        fade += 0x20;
        if (fade > m_color.m_a) {
            break;
        }
    }
    return true;
}
"""
L1 = """    for (i = 1; i < count; i++) {
        point = m_ring.Get(i);
        point->m_alpha = (int)alpha;
    }
"""
L2 = """    for (i = count - 1; i >= count - 9; i--) {
        point = m_ring.Get(i);
        point->m_alpha = fade;
        fade += 0x20;
        if (fade > m_color.m_a) {
            break;
        }
    }
"""
HEAD = """    s32 count = m_ring.m_count;
    if (count == 0) {
        return true;
    }
"""
P0 = "    BeltPoint *point = m_ring.Get(0);\n    point->m_alpha = 0.0f;\n"
REPL = {
 "blk_i": [(OLD, HEAD + P0 + "    {\n        int i;\n" + L1.replace("\n    ", "\n        ").replace("    for", "        for", 1) + "        int fade = 0;\n" + L2.replace("\n    ", "\n        ").replace("    for", "        for", 1) + "    }\n    return true;\n}\n")],
 "blk_all": [(OLD, HEAD + "    {\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    }\n    return true;\n}\n")],
 "else_blk": [(OLD, "    s32 count = m_ring.m_count;\n    if (count != 0) {\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    }\n    return true;\n}\n")],
 "else_blk_cnt_in": [(OLD, "    if (m_ring.m_count != 0) {\n    s32 count = m_ring.m_count;\n" + P0 + "    int i;\n" + L1 + "    int fade = 0;\n" + L2 + "    }\n    return true;\n}\n")],
 "fade_top": [(OLD, HEAD + P0 + "    int i;\n    int fade;\n" + L1 + "    fade = 0;\n" + L2 + "    return true;\n}\n")],
 "i_in_blk2": [(OLD, HEAD + P0 + "    {\n        int i;\n" + L1 + "    }\n    int fade = 0;\n    {\n        int i;\n" + L2 + "    }\n    return true;\n}\n")],
 "alpha_after_count": [("    int alpha = m_color.m_a;\n    if (m_color.m_a == 0) {\n        return false;\n    }\n", "    if (m_color.m_a == 0) {\n        return false;\n    }\n    int alpha = m_color.m_a;\n")],
}

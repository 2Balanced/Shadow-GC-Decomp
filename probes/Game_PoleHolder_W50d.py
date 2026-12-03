"""Wave 50 (L5): StonePole::CreateStones with the bound or start in a local."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    m_stones.clear();
    for (u32 i = 0; i < 5; i++) {"""
REPL = {
    "count_local": [(A, "    m_stones.clear();\n    u32 count = 5;\n    for (u32 i = 0; i < count; i++) {")],
    "count_local_before": [(A, "    u32 count = 5;\n    m_stones.clear();\n    for (u32 i = 0; i < count; i++) {")],
    "count_int": [(A, "    m_stones.clear();\n    int count = 5;\n    for (u32 i = 0; i < count; i++) {")],
    "start_local": [(A, "    m_stones.clear();\n    u32 first = 0;\n    for (u32 i = first; i < 5; i++) {")],
    "i_outside": [(A, "    u32 i;\n    m_stones.clear();\n    for (i = 0; i < 5; i++) {")],
    "i_before": [(A, "    u32 i = 0;\n    m_stones.clear();\n    for (; i < 5; i++) {")],
    "i_before_while": [(A, "    u32 i = 0;\n    m_stones.clear();\n    while (i < 5) {"),
                       ("this, i, m_holder->GetParams()->steps[i]));\n    }\n}", "this, i, m_holder->GetParams()->steps[i]));\n        i++;\n    }\n}")],
}

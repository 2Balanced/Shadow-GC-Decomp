"""Wave 50 (L5): StonePole::CreateStones, int counter against an unsigned long bound."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    m_stones.clear();
    for (u32 i = 0; i < 5; i++) {"""
REPL = {
    "int_5ul": [(A, "    m_stones.clear();\n    for (int i = 0; i < 5ul; i++) {")],
    "int_sizeof": [(A, "    m_stones.clear();\n    for (int i = 0; i < sizeof(m_holder->GetParams()->steps) / sizeof(m_holder->GetParams()->steps[0]); i++) {")],
    "int_sizeof_u32": [(A, "    m_stones.clear();\n    for (int i = 0; i < sizeof(m_holder->GetParams()->steps) / sizeof(u32); i++) {")],
}

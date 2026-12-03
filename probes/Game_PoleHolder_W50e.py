"""Wave 50 (L5): StonePole::CreateStones increment and test spellings."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    m_stones.clear();
    for (u32 i = 0; i < 5; i++) {
        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));
    }"""
def f(hdr, body="        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));"):
    return [(A, "    m_stones.clear();\n" + hdr + "\n" + body + "\n    }")]
REPL = {
    "preinc": f("    for (u32 i = 0; i < 5; ++i) {"),
    "pluseq": f("    for (u32 i = 0; i < 5; i += 1) {"),
    "le4": f("    for (u32 i = 0; i <= 4; i++) {"),
    "gt": f("    for (u32 i = 0; 5 > i; i++) {"),
    "ne": f("    for (u32 i = 0; i != 5; i++) {"),
    "argpost": f("    for (u32 i = 0; i < 5;) {", "        m_stones.push_back(CreateFallingStone(m_owner, this, i++, m_holder->GetParams()->steps[i]));"),
    "bodyinc": f("    for (u32 i = 0; i < 5;) {", "        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));\n        i++;"),
    "commainc": f("    for (u32 i = 0, n = 0; i < 5; i++, n++) {", "        m_stones.push_back(CreateFallingStone(m_owner, this, n, m_holder->GetParams()->steps[i]));"),
    "ptrstep": f("    for (u32 i = 0; i < 5; i++) {", "        const int *steps = m_holder->GetParams()->steps;\n        m_stones.push_back(CreateFallingStone(m_owner, this, i, steps[i]));"),
}

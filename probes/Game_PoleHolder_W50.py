"""Wave 50 (L5): StonePole::CreateStones. Retail enters the five-step loop with a `b` to the test
(cmplwi r30,5; mr r6,r30; blt), GC/2.7 drops that branch for a constant bound."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    for (u32 i = 0; i < 5; i++) {
        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));
    }"""
B = "void StonePole::CreateStones() {"
INL = "inline u32 StoneCount() {\n    return 5;\n}\n\n"
REPL = {
    "inlcount": [(B, INL + B), (A, A.replace("i < 5", "i < StoneCount()"))],
    "inlcount_int": [(B, "inline int StoneCount() {\n    return 5;\n}\n\n" + B), (A, A.replace("i < 5", "i < StoneCount()"))],
    "inlbool": [(B, "inline bool MoreStones(u32 i) {\n    return i < 5;\n}\n\n" + B), (A, A.replace("i < 5", "MoreStones(i)"))],
    "staticvar": [(B, "static u32 s_stoneCount = 5;\n\n" + B), (A, A.replace("i < 5", "i < s_stoneCount"))],
    "dowhile": [(A, """    u32 i = 0;
    do {
        m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));
    } while (++i < 5);""")],
    "gotoform": [(A, """    u32 i = 0;
    goto test;
body:
    m_stones.push_back(CreateFallingStone(m_owner, this, i, m_holder->GetParams()->steps[i]));
    i++;
test:
    if (i < 5) goto body;""")],
}

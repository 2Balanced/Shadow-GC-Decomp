"""Wave 50 (L5): StonePole::CreateStones, the loop test on a converted counter."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    m_stones.clear();
    for (u32 i = 0; i < 5; i++) {"""
REPL = {}
for t in ["int", "s32", "long", "unsigned int"]:
    for c in ["u32", "unsigned long", "unsigned int"]:
        REPL[(t + "_" + c).replace(" ", "")] = [(A, "    m_stones.clear();\n    for (%s i = 0; (%s)i < 5; i++) {" % (t, c))]

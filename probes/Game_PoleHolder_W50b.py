"""Wave 50 (L5): StonePole::CreateStones loop-counter types."""
SCORE = ["CreateStones__9StonePoleFv"]
A = """    m_stones.clear();
    for (u32 i = 0; i < 5; i++) {"""
REPL = {}
for t in ["unsigned int", "unsigned long", "int", "long", "unsigned short", "unsigned char", "short", "signed char", "size_t", "u64", "s64"]:
    REPL["t_" + t.replace(" ", "_")] = [(A, A.replace("u32 i", t + " i"))]
for t in ["unsigned int", "int", "unsigned char"]:
    REPL["tu_" + t.replace(" ", "_")] = [(A, A.replace("u32 i", t + " i").replace("i < 5", "i < 5u"))]

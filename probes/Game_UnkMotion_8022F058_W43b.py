"""Wave 43, round 2: LoadParts' part pointer (retail r30). Round 1's helpers over the scoped_array
called its inline operator[] and so were not expanded; here the helpers take the raw arrays."""
SCORE = ["LoadParts__Q218UnkMotion_8022F0584ImplFlPC15BirdMotionTable"]
SIG = [("part", r"^add\s+(r\d+),r0,r\d+$"), ("set", r"^add\s+(r\d+),r31,r\d+$"), ("this", r"^mr\s+(r\d+),r3$")]
H = "void UnkMotion_8022F058::Impl::LoadParts(s32 slot, const BirdMotionTable *table) {\n"
S = "        const BirdMotionSet *set = &table->m_sets[i];\n"
P = "        Part *part = &m_parts[i];\n"
SP = S + P
HELP = ("static inline UnkMotion_8022F058::Impl::Part *PartAt(UnkMotion_8022F058::Impl::Part *parts, int i) {\n"
        "    return &parts[i];\n}\n"
        "static inline const BirdMotionSet *SetAt(const BirdMotionSet *sets, int i) {\n    return &sets[i];\n}\n")
PI = "        Part *part = PartAt(m_parts.get(), i);\n"
SI = "        const BirdMotionSet *set = SetAt(table->m_sets, i);\n"
REPL = {
    "part_inline": [(H, HELP + H), (SP, S + PI)],
    "part_inline_first": [(H, HELP + H), (SP, PI + S)],
    "set_inline": [(H, HELP + H), (SP, SI + P)],
    "both_inline": [(H, HELP + H), (SP, SI + PI)],
    "both_inline_ps": [(H, HELP + H), (SP, PI + SI)],
}

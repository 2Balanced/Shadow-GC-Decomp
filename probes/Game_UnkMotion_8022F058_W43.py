"""Wave 43: LoadParts' part pointer (retail r30, right below the hoisted table->m_sets; GC/2.7 the
lowest register). GadgetModelInfo's update matched once a named local was initialised from an
inline function's result: the part and the set through inline helpers, and other spellings of
the part's address."""
SCORE = ["LoadParts__Q218UnkMotion_8022F0584ImplFlPC15BirdMotionTable"]
SIG = [("part", r"^add\s+(r\d+),r0,r\d+$"), ("set", r"^add\s+(r\d+),r31,r\d+$"), ("this", r"^mr\s+(r\d+),r3$")]
H = "void UnkMotion_8022F058::Impl::LoadParts(s32 slot, const BirdMotionTable *table) {\n"
S = "        const BirdMotionSet *set = &table->m_sets[i];\n"
P = "        Part *part = &m_parts[i];\n"
SP = S + P
HELP = ("static inline UnkMotion_8022F058::Impl::Part *PartAt(boost::scoped_array<UnkMotion_8022F058::Impl::Part> &parts, int i) {\n"
        "    return &parts[i];\n}\n"
        "static inline const BirdMotionSet *SetAt(const BirdMotionTable *table, int i) {\n    return &table->m_sets[i];\n}\n")
PI = "        Part *part = PartAt(m_parts, i);\n"
SI = "        const BirdMotionSet *set = SetAt(table, i);\n"
REPL = {
    "get_plus": [(SP, S + "        Part *part = m_parts.get() + i;\n")],
    "get_index": [(SP, S + "        Part *part = &m_parts.get()[i];\n")],
    "part_inline": [(H, HELP + H), (SP, S + PI)],
    "part_inline_first": [(H, HELP + H), (SP, PI + S)],
    "set_inline": [(H, HELP + H), (SP, SI + P)],
    "both_inline": [(H, HELP + H), (SP, SI + PI)],
    "both_inline_ps": [(H, HELP + H), (SP, PI + SI)],
    "part_ref": [(SP, S + "        Part &partRef = m_parts[i];\n        Part *part = &partRef;\n")],
}

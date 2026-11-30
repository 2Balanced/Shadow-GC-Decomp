"""Wave 43: fn_8043FDF8 (retail stores the format through the sequence pointer, r28)."""
SCORE = ["fn_8043FDF8"]
A = """    sequence = &player->m_sequence;
    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence->m_format = *(u16 *)(file + 0x10);
"""
REPL = {
    "base": [],
    "const_block": [("    GcaxSequence *sequence;\n", ""), (A, """    {
    GcaxSequence *const sequence = &player->m_sequence;
    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence->m_format = *(u16 *)(file + 0x10);
"""), ("    sequence->m_cursor = file + 0x28;\n", "    sequence->m_cursor = file + 0x28;\n    }\n")],
    "inl_get": [("int fn_8043FDF8(", "static GcaxSequence *SequenceOf_(GcaxPlayer *player) {\n    return &player->m_sequence;\n}\n\nint fn_8043FDF8("),
                (A, A.replace("    sequence = &player->m_sequence;\n", "    sequence = SequenceOf_(player);\n"))],
    "inl_get2": [("int fn_8043FDF8(", "static __inline GcaxSequence *SequenceOf_(GcaxPlayer *player) {\n    return &player->m_sequence;\n}\n\nint fn_8043FDF8("),
                (A, A.replace("    sequence = &player->m_sequence;\n", "    sequence = SequenceOf_(player);\n"))],
    "file_first": [(A, """    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence = &player->m_sequence;
    sequence->m_format = *(u16 *)(file + 0x10);
""")],
}

"""Wave 45 (t1): fn_80413318 (4 rows): the ARAM reads through an inline helper that subtracts the
offset itself."""
H = "/* Takes a reference to a motion, reading it back from ARAM when it is not in memory. */\n"
C1 = "            fn_804211E4(buffer, desc->m_nameAddr - nameOffset, nameLength);\n"
C2 = "            fn_804211E4(cursor, desc->m_dataAddr - dataOffset, dataLength);\n"
C3 = "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);\n"
ALTS = {
    "helpers": (H, ["inline void ReadAligned(void *mram, u32 aram, s32 offset, s32 length) {\n    fn_804211E4(mram, aram - offset, length);\n}\n"
                    "inline u8 *ReadAligned2(u8 *mram, u32 aram, s32 offset, s32 length) {\n    fn_804211E4(mram, aram - offset, length);\n    return mram + offset;\n}\n" + H]),
    "c1": (C1, ["            ReadAligned(buffer, desc->m_nameAddr, nameOffset, nameLength);\n"]),
    "c2": (C2, ["            ReadAligned(cursor, desc->m_dataAddr, dataOffset, dataLength);\n"]),
    "c3": (C3, ["                ReadAligned(cursor, desc->m_eventAddr, eventOffset, eventLength);\n"]),
}
ALTS_MODE = "cross"

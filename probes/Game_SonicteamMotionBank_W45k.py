"""Wave 45 (t1): fn_80413318 (4 rows): the third copy's argument set-up (retail mr r3, mr r5,
then the address's subf)."""
H = "/* Takes a reference to a motion, reading it back from ARAM when it is not in memory. */\n"
T = """            if (desc->m_eventAddr != 0) {
                cursor += dataLength;
                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);
"""
ALTS = {
    "helpers": (H, ["inline void ReadFromAram(void *mram, u32 aram, u32 length) {\n    fn_804211E4(mram, aram, length);\n}\n"
                    "inline void ReadFromAram2(void *mram, u32 length, u32 aram) {\n    fn_804211E4(mram, aram, length);\n}\n" + H]),
    "third": (T, [T.replace("fn_804211E4(cursor,", "ReadFromAram(cursor,"),
                  T.replace("fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength)", "ReadFromAram2(cursor, eventLength, desc->m_eventAddr - eventOffset)"),
                  T.replace("                cursor += dataLength;\n                fn_804211E4(cursor,", "                fn_804211E4(cursor += dataLength,"),
                  T.replace("                cursor += dataLength;\n", "                cursor = cursor + dataLength;\n"),
                  T.replace("fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength)", "fn_804211E4(cursor, desc->m_eventAddr - eventOffset, (u32)eventLength)"),
                  T.replace("fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength)", "fn_804211E4((void *)cursor, desc->m_eventAddr - eventOffset, eventLength)"),
                  ]),
}
ALTS_MODE = "cross"

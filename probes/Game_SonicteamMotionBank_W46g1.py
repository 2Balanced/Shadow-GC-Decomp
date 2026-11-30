"""Wave 46 (g1): fn_80413318's third ARAM read set-up."""
SCORE = ["fn_80413318"]
NL = chr(10)
E = "    s32 eventLength;" + NL
C3 = "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);"
REPL = {
    "u32len": [(E, "    u32 eventLength;" + NL)],
    "u32len_nocast": [(E, "    u32 eventLength;" + NL), ("(s32)(eventOffset + desc->m_eventSize)", "(eventOffset + desc->m_eventSize)")],
    "u32off": [("    s32 eventOffset;" + NL, "    u32 eventOffset;" + NL)],
    "u32both": [("    s32 eventOffset;" + NL, "    u32 eventOffset;" + NL), (E, "    u32 eventLength;" + NL)],
    "argcast": [(C3, "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, (u32)eventLength);")],
}
F = "void fn_80413318(u16 id) {"
REPL["sched_off"] = [(F, "#pragma scheduling off" + NL + F)]
B3 = "                cursor += dataLength;" + NL + C3
REPL["src_first"] = [(B3, "                u32 source = desc->m_eventAddr - eventOffset;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, source, eventLength);")]
REPL["src_first2"] = [(B3, "                u32 source;" + NL + "                source = desc->m_eventAddr - eventOffset;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, source, eventLength);")]
REPL["len_first"] = [(B3, "                u32 length = eventLength;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, length);")]

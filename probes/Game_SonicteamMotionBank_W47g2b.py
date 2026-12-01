"""Wave 47 (g2): fn_80413318's third ARAM read: the source address formed before the cursor step."""
SCORE = ["fn_80413318"]
NL = chr(10)
OLD = ("                cursor += dataLength;" + NL +
       "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);" + NL)
REPL = {
    "s1": [(OLD, "                u32 from = desc->m_eventAddr - eventOffset;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, from, eventLength);" + NL)],
    "s1s": [(OLD, "                s32 from = desc->m_eventAddr - eventOffset;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, from, eventLength);" + NL)],
    "s2": [(OLD, "                cursor += dataLength;" + NL + "                u32 from = desc->m_eventAddr - eventOffset;" + NL + "                fn_804211E4(cursor, from, eventLength);" + NL)],
    "s3": [(OLD, "                eventOffset = desc->m_eventAddr - eventOffset;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, eventOffset, eventLength);" + NL)],
}
def a2(e, c="cursor", l="eventLength"):
    return [(OLD, "                cursor += dataLength;" + NL + "                fn_804211E4(%s, %s, %s);" % (c, e, l) + NL)]
REPL.update({
    "neg_add": a2("-eventOffset + desc->m_eventAddr"),
    "add_neg": a2("desc->m_eventAddr + -eventOffset"),
    "u32off": a2("desc->m_eventAddr - (u32)eventOffset"),
    "cur_plus": [(OLD, "                fn_804211E4(cursor += dataLength, desc->m_eventAddr - eventOffset, eventLength);" + NL)],
    "cur_add_expr": [(OLD, "                fn_804211E4(cursor = cursor + dataLength, desc->m_eventAddr - eventOffset, eventLength);" + NL)],
    "len_first": [(OLD, "                u32 length = eventLength;" + NL + "                cursor += dataLength;" + NL + "                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, length);" + NL)],
})

"""Wave 45 (t1): fn_80413318 after the misalignment through Misalign32 (18 rows): the cursor
ahead of the buffer, the allocation size's association and the event length's round-up."""
ALTS = {
    "decl": ("    u8 *buffer;\n    u8 *cursor;\n", ["    u8 *cursor;\n    u8 *buffer;\n"]),
    "sum": ("fn_80411134(1, nameLength + dataLength + eventLength + 0x40);",
            ["fn_80411134(1, (nameLength + dataLength) + eventLength + 0x40);",
             "fn_80411134(1, ((nameLength + dataLength) + eventLength) + 0x40);",
             "fn_80411134(1, (u32)(nameLength + dataLength + eventLength + 0x40));",
             "fn_80411134(1, nameLength + dataLength + eventLength + 0x40u);",
             "AllocBankMemory(nameLength + dataLength + eventLength + 0x40);"]),
    "ev": ("            eventLength = desc->m_eventSize != 0 ? eventOffset + desc->m_eventSize : 0;\n",
           ["            if (desc->m_eventSize != 0) {\n                eventLength = eventOffset + desc->m_eventSize;\n            } else {\n                eventLength = 0;\n            }\n",
            "            eventLength = desc->m_eventSize ? eventOffset + desc->m_eventSize : 0;\n"]),
}
ALTS_MODE = "cross"

"""Wave 45 (t1): fn_80413318 (6 rows): the event length's round-up (retail tests the masked value
before its copy) and the allocation size's association."""
EV = "            eventLength = desc->m_eventSize != 0 ? eventOffset + desc->m_eventSize : 0;\n"
RU = "            ROUND_UP_32(nameLength);\n            ROUND_UP_32(dataLength);\n            ROUND_UP_32(eventLength);\n"
ALTS = {
    "ev": (EV, ["            eventLength = 0;\n            if (desc->m_eventSize != 0) {\n                eventLength = eventOffset + desc->m_eventSize;\n            }\n",
                "            eventLength = desc->m_eventSize != 0 ? desc->m_eventSize + eventOffset : 0;\n",
                "            eventLength = desc->m_eventSize != 0 ? (s32)(eventOffset + desc->m_eventSize) : 0;\n",
                "            eventLength = desc->m_eventSize != 0 ? eventOffset + (s32)desc->m_eventSize : 0;\n"]),
    "ru": (RU, ["            ROUND_UP_32(nameLength);\n            ROUND_UP_32(dataLength);\n            if (eventLength % 32) {\n                eventLength += 32 - eventLength % 32;\n            }\n",
                "            ROUND_UP_32(eventLength);\n            ROUND_UP_32(nameLength);\n            ROUND_UP_32(dataLength);\n",
                "            ROUND_UP_32(nameLength);\n            ROUND_UP_32(dataLength);\n            if (eventLength % 32) {\n                eventLength = eventLength + 32 - eventLength % 32;\n            }\n"]),
    "sum": ("fn_80411134(1, nameLength + dataLength + eventLength + 0x40);",
            ["fn_80411134(1, (nameLength + dataLength) + eventLength + 0x40);",
             "fn_80411134(1, eventLength + (nameLength + dataLength) + 0x40);",
             "fn_80411134(1, nameLength + dataLength + (eventLength + 0x40));",
             "fn_80411134(1, 0x40 + nameLength + dataLength + eventLength);"]),
}
ALTS_MODE = "cross"

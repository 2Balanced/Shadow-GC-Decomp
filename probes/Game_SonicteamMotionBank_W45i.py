"""Wave 45 (t1): fn_80413318 (10 rows): the order of the four offset/length statements, the
event length's round-up and the third copy's arguments."""
import itertools
L = ["            nameOffset = desc->m_nameAddr & 0x1F;\n",
     "            dataOffset = desc->m_dataAddr & 0x1F;\n",
     "            nameLength = nameOffset + desc->m_nameSize;\n",
     "            dataLength = dataOffset + desc->m_dataSize;\n"]
orders = []
for p in itertools.permutations(range(4)):
    if p.index(0) < p.index(2) and p.index(1) < p.index(3) and p != (0, 1, 2, 3):
        orders.append("".join(L[i] for i in p))
orders.append("            nameOffset = desc->m_nameAddr & 0x1F;\n            dataOffset = desc->m_dataAddr & 0x1F;\n"
              "            nameLength = desc->m_nameSize + nameOffset;\n            dataLength = desc->m_dataSize + dataOffset;\n")
ALTS = {
    "ord": ("".join(L), orders),
    "third": ("                fn_804211E4(cursor, desc->m_eventAddr - eventOffset, eventLength);\n",
              ["                u32 aram = desc->m_eventAddr - eventOffset;\n                fn_804211E4(cursor, aram, eventLength);\n",
               "                fn_804211E4(cursor, desc->m_eventAddr - (u32)eventOffset, eventLength);\n",
               "                fn_804211E4(cursor, (u32)(desc->m_eventAddr - eventOffset), eventLength);\n"]),
}
ALTS_MODE = "cross"

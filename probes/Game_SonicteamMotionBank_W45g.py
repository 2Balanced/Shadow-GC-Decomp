"""Wave 45 (t1): fn_80413318: entry (retail r31, ours r21: retail colours it with the 19+
neighbour values) through the allocation wrapper and inline helpers in its range."""
H = "/* Takes a reference to a motion, reading it back from ARAM when it is not in memory. */\n"
ALTS = {
    "alloc": ("            entry = (MotionBankEntry *)AllocBankMemory(nameLength + dataLength + eventLength + 0x40);\n",
              ["            entry = (MotionBankEntry *)fn_80411134(1, nameLength + dataLength + eventLength + 0x40);\n"]),
    "helpers": (H, ["inline u8 *EntryBuffer(MotionBankEntry *entry) {\n    return (u8 *)entry + 0x20;\n}\n"
                    "inline u32 Misalign32(const u8 *p) {\n    return (u32)p & 0x1F;\n}\n" + H]),
    "buf": ("            buffer = (u8 *)entry + 0x20;\n", ["            buffer = EntryBuffer(entry);\n"]),
    "mis": ("            if ((u32)buffer & 0x1F) {\n                buffer += 0x20 - ((u32)buffer & 0x1F);\n",
            ["            if (Misalign32(buffer)) {\n                buffer += 0x20 - Misalign32(buffer);\n",
             "            if ((u32)buffer & 0x1F) {\n                buffer += 0x20 - Misalign32(buffer);\n"]),
}
ALTS_MODE = "cross"

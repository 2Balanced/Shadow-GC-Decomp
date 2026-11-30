"""Wave 45 (t1): fn_80411DEC (17 rows): retail colours type & 0x8000 ahead of (u16)type, ours the
other way round; spellings of the compare and of the two flag tests."""
ALTS = {
    "cmp": ("        if ((u32)event->m_type == (u32)type) {\n",
            ["        if ((u32)event->m_type == (u16)type) {\n", "        if (event->m_type == (u32)type) {\n",
             "        if ((u16)event->m_type == (u32)type) {\n", "        if ((int)event->m_type == (int)type) {\n",
             "        if ((u32)type == (u32)event->m_type) {\n"]),
    "t8": ("            if (type & 0x8000) {\n", ["            if ((type & 0x8000) != 0) {\n", "            if (type & 0x8000u) {\n", "            if ((u32)type & 0x8000) {\n"]),
    "t4": ("            } else if (type & 0x4000) {\n", ["            } else if ((type & 0x4000) != 0) {\n", "            } else if ((u32)type & 0x4000) {\n"]),
}
ALTS_MODE = "cross"

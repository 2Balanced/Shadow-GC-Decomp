"""Wave 44: RelocateFile.  Retail forms the first chunk's address in the chunk pointer's register
(r29) and copies it to the base's (r30)."""
SCORE = ["RelocateFile__Q24Chao3CSDFPPvPv"]
A = "    base = (u8 *)data + ((SFileHeader *)data)->m_dataOffset;\n    chunk = (SChunk *)base;\n"
REPL = {
    "base": [],
    "chunk_first": [(A, "    chunk = (SChunk *)((u8 *)data + ((SFileHeader *)data)->m_dataOffset);\n    base = (u8 *)chunk;\n")],
}
CF = REPL["chunk_first"]
F = "    for (i = 0; i < count; i++) {\n        if (chunk->m_id == 'nCPJ') {"
T = "        chunk = (SChunk *)((u8 *)chunk + size);\n        chunk = (SChunk *)((u8 *)chunk + 8);\n    }\n"
T1 = "        chunk = (SChunk *)((u8 *)chunk + size);\n    }\n"
INC = "chunk = (SChunk *)((u8 *)chunk + 8)"
REPL.update({
    "for_inc": [(F, F.replace("i++", "i++, " + INC)), (T, T1)],
    "for_inc_first": [(F, F.replace("i++", INC + ", i++")), (T, T1)],
    "cf_for_inc": CF + [(F, F.replace("i++", "i++, " + INC)), (T, T1)],
    "cf_for_inc_first": CF + [(F, F.replace("i++", INC + ", i++")), (T, T1)],
})
RL = "            u32 *p = (u32 *)(base + (*offset++ & ~3));\n            *p += (u32)base;\n"
RC = "            u32 *p = (u32 *)((u8 *)chunk + (*offset++ & ~3));\n            *p += (u32)chunk;\n"
DECL = "    s32 count;\n    u8 *base;\n    SChunk *chunk;\n    s32 i;\n    u32 size;\n"
REPL.update({
    "cf_rc": CF + [(RL, RC)],
    "cf_rc_base_after": [(A, "    chunk = (SChunk *)((u8 *)data + ((SFileHeader *)data)->m_dataOffset);\n"), (RL, RC), ("    \n    for (i = 0; i < count; i++) {\n        if (chunk->m_id == 'nCPJ') {", "    base = (u8 *)chunk;\n    for (i = 0; i < count; i++) {\n        if (chunk->m_id == 'nCPJ') {")],
    "cf_rc_d1": CF + [(RL, RC), (DECL, "    s32 count;\n    SChunk *chunk;\n    u8 *base;\n    s32 i;\n    u32 size;\n")],
    "cf_rc_d2": CF + [(RL, RC), (DECL, "    u8 *base;\n    SChunk *chunk;\n    s32 count;\n    s32 i;\n    u32 size;\n")],
    "cf_rc_d3": CF + [(RL, RC), (DECL, "    s32 count;\n    u8 *base;\n    s32 i;\n    SChunk *chunk;\n    u32 size;\n")],
    "cf_d1": CF + [(DECL, "    s32 count;\n    SChunk *chunk;\n    u8 *base;\n    s32 i;\n    u32 size;\n")],
})
REPL.update({
    "cf_rc_inc": CF + [(RL, RC), (F, F.replace("i++", "i++, " + INC)), (T, T1)],
    "cf_rc_inc_first": CF + [(RL, RC), (F, F.replace("i++", INC + ", i++")), (T, T1)],
    "cf_rc_while": CF + [(RL, RC), (F, "    i = 0;\n    while (i < count) {\n        if (chunk->m_id == 'nCPJ') {"), (T, "        chunk = (SChunk *)((u8 *)chunk + size);\n        i++;\n        chunk = (SChunk *)((u8 *)chunk + 8);\n    }\n")],
})
BODY_OLD = """    chunk = (SChunk *)base;
    {
        SRelocTable *relocs = (SRelocTable *)((u8 *)data + ((SFileHeader *)data)->m_relocOffset);
        u32 *offset = relocs->m_offsets;
        for (i = relocs->m_count; i > 0; i--) {
            u32 *p = (u32 *)(base + (*offset++ & ~3));
            *p += (u32)base;
        }
    }
    
    for (i = 0; i < count; i++) {
        if (chunk->m_id == 'nCPJ') {
            if (project != 0) {
                *project = base + chunk->m_offset;
            }
        } else if (chunk->m_id == g_chunkEnd) {
            return;
        }
        if (GetPlatform()->IsSwapped()) {
            u32 v = chunk->m_size;
            size = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);
        } else {
            size = chunk->m_size;
        }
        chunk = (SChunk *)((u8 *)chunk + size);
        chunk = (SChunk *)((u8 *)chunk + 8);
    }
"""
def body(first, reloc_with, tail):
    return """    %s
    {
        SRelocTable *relocs = (SRelocTable *)((u8 *)data + ((SFileHeader *)data)->m_relocOffset);
        u32 *offset = relocs->m_offsets;
        for (i = relocs->m_count; i > 0; i--) {
            u32 *p = (u32 *)(%s + (*offset++ & ~3));
            *p += (u32)%s;
        }
    }

    for (i = 0; i < count; i++) {
        if (((SChunk *)ptr)->m_id == 'nCPJ') {
            if (project != 0) {
                *project = base + ((SChunk *)ptr)->m_offset;
            }
        } else if (((SChunk *)ptr)->m_id == g_chunkEnd) {
            return;
        }
        if (GetPlatform()->IsSwapped()) {
            u32 v = ((SChunk *)ptr)->m_size;
            size = (v >> 24) | ((v >> 8) & 0xFF00) | ((v & 0xFF00) << 8) | (v << 24);
        } else {
            size = ((SChunk *)ptr)->m_size;
        }
%s    }
""" % (first, reloc_with, reloc_with, tail)
PD = [("    SChunk *chunk;\n    s32 i;\n    u32 size;\n    if (project == 0)", "    u8 *ptr;\n    s32 i;\n    u32 size;\n    if (project == 0)")]
A1 = "    base = (u8 *)data + ((SFileHeader *)data)->m_dataOffset;\n"
T2 = "        ptr += size;\n        ptr += 8;\n"
REPL.update({
    "u8_a": PD + [(A1 + BODY_OLD, A1 + body("ptr = base;", "base", T2))],
    "u8_b": PD + [(A1 + BODY_OLD, "    ptr = (u8 *)data + ((SFileHeader *)data)->m_dataOffset;\n" + body("base = ptr;", "ptr", T2))],
    "u8_c": PD + [(A1 + BODY_OLD, "    ptr = (u8 *)data + ((SFileHeader *)data)->m_dataOffset;\n" + body("base = ptr;", "base", T2))],
    "u8_d": PD + [(A1 + BODY_OLD, A1 + body("ptr = base;", "ptr", T2))],
    "u8_e": PD + [(A1 + BODY_OLD, A1 + body("ptr = base;", "base", "        ptr += size + 8;\n"))],
})

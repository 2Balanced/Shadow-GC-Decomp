# Wave 51 (agent M8): fn_8043CA7C's set-up block and the sample format (opt_common_subs off).
SCORE = ["fn_8043CA7C"]
H0 = """    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);
    sample += *(u32 *)region * sizeof(GcaxSample);
    player = voice->m_group->m_owner;
    channel = voice->m_group->m_channel;
    curve = first + r[5] * 0x80;
"""
HV = {
 "h_grp": """    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);
    group = voice->m_group;
    sample += *(u32 *)region * sizeof(GcaxSample);
    player = group->m_owner;
    channel = group->m_channel;
    curve = first + r[5] * 0x80;
""",
 "h_grp2": """    group = voice->m_group;
    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);
    sample += *(u32 *)region * sizeof(GcaxSample);
    player = group->m_owner;
    channel = group->m_channel;
    curve = first + r[5] * 0x80;
""",
 "h_one": """    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);
    player = voice->m_group->m_owner;
    channel = voice->m_group->m_channel;
    curve = first + r[5] * 0x80;
""",
 "h_one2": """    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * 0x50;
    player = voice->m_group->m_owner;
    channel = voice->m_group->m_channel;
    curve = first + r[5] * 0x80;
""",
}
D0 = "    u8 *curve;\n"
REPL = {}
for k, v in HV.items():
    REPL[k] = [(H0, v), (D0, D0 + "    GcaxGroup *group;\n")]

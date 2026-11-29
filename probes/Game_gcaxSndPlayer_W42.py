"""Wave 42: fn_8043DAE4 (retail: the bend masked in place in r5, the channel in r4)."""
SCORE = ["fn_8043DAE4"]
SIG = "void fn_8043DAE4(GcaxPlayer *player, u8 channel, u32 value) {\n"
BEND = """    value &= 0x3FFF;
    player->m_channels[channel].m_bendRaw = value;
    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;
"""
REPL = {
    "prop_off": [(SIG, "#pragma opt_propagation off\n" + SIG), ("    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n}\n",
                  "    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n}\n#pragma opt_propagation reset\n")],
    "register_kw": [(SIG, "void fn_8043DAE4(GcaxPlayer *player, u8 channel, register u32 value) {\n")],
    "assign_full": [(BEND, "    value = value & 0x3FFF;\n    player->m_channels[channel].m_bendRaw = value;\n    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n")],
    "assign_in_store": [(BEND, "    player->m_channels[channel].m_bendRaw = (value &= 0x3FFF);\n    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n")],
    "chan_first": [(BEND, "    GcaxChannel *c = &player->m_channels[channel];\n    value &= 0x3FFF;\n    c->m_bendRaw = value;\n    c->m_bend = c->m_bendRaw - 0x2000;\n")],
    "chan_first_mask_in_store": [(BEND, "    GcaxChannel *c = &player->m_channels[channel];\n    c->m_bendRaw = value & 0x3FFF;\n    c->m_bend = c->m_bendRaw - 0x2000;\n")],
    "int_ch_copy": [(BEND, "    int ch = channel;\n    value &= 0x3FFF;\n    player->m_channels[ch].m_bendRaw = value;\n    player->m_channels[ch].m_bend = player->m_channels[ch].m_bendRaw - 0x2000;\n")],
    "macro": [(SIG, "#define SET_BEND(p, ch, v) ((p)->m_channels[ch].m_bendRaw = (v), (p)->m_channels[ch].m_bend = (p)->m_channels[ch].m_bendRaw - 0x2000)\n" + SIG),
              (BEND, "    value &= 0x3FFF;\n    SET_BEND(player, channel, value);\n")],
    "inline_setter": [(SIG, "static inline void SetBend(GcaxChannel *c, u32 v) {\n    c->m_bendRaw = v;\n    c->m_bend = c->m_bendRaw - 0x2000;\n}\n" + SIG),
                      (BEND, "    value &= 0x3FFF;\n    SetBend(&player->m_channels[channel], value);\n")],
    "inline_setter_mask_arg": [(SIG, "static inline void SetBend(GcaxChannel *c, u32 v) {\n    c->m_bendRaw = v;\n    c->m_bend = c->m_bendRaw - 0x2000;\n}\n" + SIG),
                      (BEND, "    SetBend(&player->m_channels[channel], value & 0x3FFF);\n")],
    "inline_setter2": [(SIG, "static inline void SetBend(GcaxPlayer *p, int ch, u32 v) {\n    p->m_channels[ch].m_bendRaw = v;\n    p->m_channels[ch].m_bend = p->m_channels[ch].m_bendRaw - 0x2000;\n}\n" + SIG),
                      (BEND, "    SetBend(player, channel, value & 0x3FFF);\n")],
    "inline_setter2_masked": [(SIG, "static inline void SetBend(GcaxPlayer *p, int ch, u32 v) {\n    v &= 0x3FFF;\n    p->m_channels[ch].m_bendRaw = v;\n    p->m_channels[ch].m_bend = p->m_channels[ch].m_bendRaw - 0x2000;\n}\n" + SIG),
                      (BEND, "    SetBend(player, channel, value);\n")],
    "sched_off": [(SIG, "#pragma scheduling off\n" + SIG), ("    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n}\n",
                  "    player->m_channels[channel].m_bend = player->m_channels[channel].m_bendRaw - 0x2000;\n}\n#pragma scheduling reset\n")],
}

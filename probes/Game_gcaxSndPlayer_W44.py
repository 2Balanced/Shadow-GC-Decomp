"""Wave 44: fn_8043E0E8 with the channel loop in an inline function (the `mr r23,r21` copy), looking
for retail's counter r21 / channel pointer r22: the channel as a named local, the channels as the
inline's parameter, the reset through a macro over the channel pointer."""
import os
_old = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_gcaxSndPlayer.py"), encoding="utf-8").read(), _old)
SCORE = ["fn_8043E0E8"]
RESET_FN = _old["RESET_FN"]; LOOP = _old["LOOP"]; DECL = _old["DECL"]; DECL_NOJ = _old["DECL_NOJ"]; MACRO = _old["MACRO"]
CM = """#define RESET_CH(c)                                                             \
    {                                                                                              \
        u32 interrupt = OSDisableInterrupts();                                                     \
        (c)->field_0x0 = 0;                                               \
        (c)->m_volume = 100;                                              \
        (c)->m_pan = 0x40;                                                \
        (c)->m_bendRaw = 0x2000;                                          \
        (c)->m_expression = 0x7F;                                         \
        (c)->m_depth = 0;                                                 \
        (c)->field_0x28 = 0;                                              \
        (c)->field_0x24 = -1;                                             \
        (c)->field_0x38 = 0x88888888;                                     \
        (c)->field_0x3C = 2290649344.0f;                                  \
        (c)->field_0x40 = 2290649344.0f;                                  \
        OSRestoreInterrupts(interrupt);                                                            \
    }

"""
REPL = {"base": []}
def v(name, fn, call):
    REPL[name] = [(RESET_FN, MACRO + CM + fn + "\n" + RESET_FN), (LOOP, "    " + call + ";\n"), (DECL, DECL_NOJ)]
SIG = "static inline void InitChannels(GcaxPlayer *player) {\n"
v("c_before_j", SIG + "    GcaxChannel *c;\n    int j;\n    for (j = 0; j < 16; j++) {\n        c = &player->m_channels[j];\n        c->field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player)")
v("c_after_j", SIG + "    int j;\n    GcaxChannel *c;\n    for (j = 0; j < 16; j++) {\n        c = &player->m_channels[j];\n        c->field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player)")
v("c_in_loop", SIG + "    int j;\n    for (j = 0; j < 16; j++) {\n        GcaxChannel *c = &player->m_channels[j];\n        c->field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player)")
v("c_mixed", SIG + "    int j;\n    for (j = 0; j < 16; j++) {\n        GcaxChannel *c = &player->m_channels[j];\n        player->m_channels[j].field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player)")
v("c_mixed2", SIG + "    int j;\n    for (j = 0; j < 16; j++) {\n        GcaxChannel *c = &player->m_channels[j];\n        c->field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n}\n", "InitChannels(player)")
SIGC = "static inline void InitChannels(GcaxChannel *channels) {\n"
v("chans_index", SIGC + "    int j;\n    for (j = 0; j < 16; j++) {\n        channels[j].field_0x4 = j;\n        RESET_CH(&channels[j]);\n    }\n}\n", "InitChannels(player->m_channels)")
v("chans_c", SIGC + "    int j;\n    for (j = 0; j < 16; j++) {\n        GcaxChannel *c = &channels[j];\n        c->field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player->m_channels)")
v("chans_c_before", SIGC + "    GcaxChannel *c;\n    int j;\n    for (j = 0; j < 16; j++) {\n        c = &channels[j];\n        c->field_0x4 = j;\n        RESET_CH(c);\n    }\n}\n", "InitChannels(player->m_channels)")
v("chans_walk", SIGC + "    int j;\n    for (j = 0; j < 16; j++, channels++) {\n        channels->field_0x4 = j;\n        RESET_CH(channels);\n    }\n}\n", "InitChannels(player->m_channels)")
SIGN = "static inline void InitChannels(GcaxPlayer *player, int count) {\n"
v("count_param", SIGN + "    int j;\n    for (j = 0; j < count; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n}\n", "InitChannels(player, 16)")
SIGJ = "static inline void InitChannels(GcaxPlayer *player, int j) {\n"
v("j_param", SIGJ + "    for (; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n}\n", "InitChannels(player, 0)")
v("j_param_first", "static inline void InitChannels(int j, GcaxPlayer *player) {\n" + "    for (; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n}\n", "InitChannels(0, player)")

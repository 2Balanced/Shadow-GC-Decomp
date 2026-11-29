"""Wave 42: fn_8043E0E8 with the channel loop in an inline function (the `mr r23,r21` copy appears),
looking for retail's counter r21 / channel pointer r22 (the inline form gives them the other way)."""
import os
_old = {"__file__": ""}
exec(open(os.path.join(os.path.dirname(__file__), "Game_gcaxSndPlayer.py"), encoding="utf-8").read(), _old)
SCORE = ["fn_8043E0E8"]
MACRO = _old["MACRO"]
RESET_FN = _old["RESET_FN"]
LOOP = _old["LOOP"]
DECL = _old["DECL"]
DECL_NOJ = _old["DECL_NOJ"]


def init(body, sig="static inline void InitChannels(GcaxPlayer *player) {\n"):
    return MACRO + sig + body + "}\n\n"


V = {
    "reg_j": ("    register int j;\n    for (j = 0; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n", None, "InitChannels(player)"),
    "p_copy_before": ("    GcaxPlayer *p = player;\n    int j;\n    for (j = 0; j < 16; j++) {\n        p->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(p, j);\n    }\n", None, "InitChannels(player)"),
    "p_copy_after": ("    int j;\n    GcaxPlayer *p = player;\n    for (j = 0; j < 16; j++) {\n        p->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(p, j);\n    }\n", None, "InitChannels(player)"),
    "p_const_before": ("    GcaxPlayer *const p = player;\n    int j;\n    for (j = 0; j < 16; j++) {\n        p->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(p, j);\n    }\n", None, "InitChannels(player)"),
    "j_init_decl": ("    int j = 0;\n    for (; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n", None, "InitChannels(player)"),
    "ret_int": ("    int j;\n    for (j = 0; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n    return j;\n", "static inline int InitChannels(GcaxPlayer *player) {\n", "InitChannels(player)"),
    "const_param": ("    int j;\n    for (j = 0; j < 16; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n", "static inline void InitChannels(GcaxPlayer *const player) {\n", "InitChannels(player)"),
    "j_param_ptr": ("    for (*j = 0; *j < 16; (*j)++) {\n        player->m_channels[*j].field_0x4 = *j;\n        RESET_CHANNEL(player, *j);\n    }\n", "static inline void InitChannels(GcaxPlayer *player, int *j) {\n", "InitChannels(player, &j)"),
    "two_counters": ("    int j, k;\n    for (j = 0, k = 0; j < 16; j++, k++) {\n        player->m_channels[k].field_0x4 = j;\n        RESET_CHANNEL(player, k);\n    }\n", None, "InitChannels(player)"),
    "count_first": ("    int j;\n    int n = 16;\n    for (j = 0; j < n; j++) {\n        player->m_channels[j].field_0x4 = j;\n        RESET_CHANNEL(player, j);\n    }\n", None, "InitChannels(player)"),
}
REPL = {}
for name, (body, sig, call) in V.items():
    pre = init(body, sig) if sig else init(body)
    decl = DECL if "&j" in call else DECL_NOJ
    REPL[name] = [(RESET_FN, pre + RESET_FN), (LOOP, "    " + call + ";\n"), (DECL, decl)]
SETUP = _old["SETUP_BODY"]
TAIL_INL = MACRO + """static inline GcaxPlayer *SetUpPlayer_(GcaxPlayer *player, u32 interrupt) {
    int j;
    memset(player, 0, sizeof(GcaxPlayer));
    player->m_flags |= 0x80000000;
    player->m_volume = 0.0f;
    player->field_0xC = 0.0f;
    player->m_speed = 1.0f;
    player->field_0x28 = 0.0f;
    player->field_0x10 = 1.0f;
    player->m_volumeFade.m_remaining = -1.0f;
    player->m_speedFade.m_remaining = -1.0f;
    for (j = 0; j < 16; j++) {
        player->m_channels[j].field_0x4 = j;
        RESET_CHANNEL(player, j);
    }
    OSRestoreInterrupts(interrupt);
    return player;
}

"""
END = "    OSRestoreInterrupts(interrupt);\n    return player;\n}\n"
REPL["tail_inline"] = [(RESET_FN, TAIL_INL + RESET_FN), (SETUP + END, "    return SetUpPlayer_(&lbl_805F1404->m_players[i], interrupt);\n}\n"), (DECL, DECL_NOJ)]
REPL["preinc"] = [(LOOP, LOOP.replace("j++", "++j"))]
REPL["u32j"] = [(DECL, DECL.replace("    int j;\n", "    u32 j;\n"))]
REPL["do_loop"] = [(LOOP, "    j = 0;\n    do {\n        player->m_channels[j].field_0x4 = j;\n        ResetChannel(player, j);\n        j++;\n    } while (j < 16);\n")]
REPL["j_last_decl"] = [(DECL, DECL.replace("    int j;\n", "") + "    int j;\n")]
ONE = MACRO + """static inline void InitChannel_(GcaxPlayer *player, int j) {
    player->m_channels[j].field_0x4 = j;
    RESET_CHANNEL(player, j);
}

"""
ONE_C = MACRO + """static inline void InitChannel_(GcaxChannel *channel, int j) {
    channel->field_0x4 = j;
    {
        u32 interrupt = OSDisableInterrupts();
        channel->field_0x0 = 0;
        channel->m_volume = 100;
        channel->m_pan = 0x40;
        channel->m_bendRaw = 0x2000;
        channel->m_expression = 0x7F;
        channel->m_depth = 0;
        channel->field_0x28 = 0;
        channel->field_0x24 = -1;
        channel->field_0x38 = 0x88888888;
        channel->field_0x3C = 2290649344.0f;
        channel->field_0x40 = 2290649344.0f;
        OSRestoreInterrupts(interrupt);
    }
}

"""
REPL["one_inline"] = [(RESET_FN, ONE + RESET_FN), (LOOP, "    for (j = 0; j < 16; j++) {\n        InitChannel_(player, j);\n    }\n")]
REPL["one_inline_ch"] = [(RESET_FN, ONE_C + RESET_FN), (LOOP, "    for (j = 0; j < 16; j++) {\n        InitChannel_(&player->m_channels[j], j);\n    }\n")]
SB = _old["SETUP_BODY"]
LOOP_NOINIT = SB.replace("    for (j = 0; j < 16; j++) {", "    for (; j < 16; j++) {")
POS = {
    "after_memset": "    memset(player, 0, sizeof(GcaxPlayer));\n",
    "after_flags": "    player->m_flags |= 0x80000000;\n",
    "after_volume": "    player->m_volume = 0.0f;\n",
    "after_speedfade": "    player->m_speedFade.m_remaining = -1.0f;\n",
}
for k, anchor in POS.items():
    REPL["j0_" + k] = [(SB, LOOP_NOINIT.replace(anchor, anchor + "    j = 0;\n"))]
REPL["j0_before_memset"] = [(SB, LOOP_NOINIT.replace("    memset(player, 0, sizeof(GcaxPlayer));\n", "    j = 0;\n    memset(player, 0, sizeof(GcaxPlayer));\n"))]
_PS = "GcaxPlayer *fn_8043E0E8(void) {\n"
_PE = "    OSRestoreInterrupts(interrupt);\n    return player;\n}\n"
for k in list(POS) + ["before_memset"]:
    REPL["pj0_" + k] = REPL["j0_" + k] + [(_PS, "#pragma opt_propagation off\n" + _PS), (_PE, _PE + "#pragma opt_propagation reset\n")]

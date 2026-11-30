"""Wave 44: fn_8043FDF8. Retail keeps the sequence pointer in a register of its own (r28, the
entry's) and gives the file the player's r30; GC/2.7 folds the sequence into 72(player). Here the
set-up is an inline function whose parameters are the sequence and the file."""
SCORE = ["fn_8043FDF8"]
OLD = """    sequence = &player->m_sequence;
    file = (u8 *)table + (*entry & 0xFFFFFF);
    sequence->m_format = *(u16 *)(file + 0x10);
    memset(sequence, 0, sizeof(GcaxSequence));
    sequence->m_division = *(u16 *)(file + 0x1E);
    sequence->m_lastTime = sequence->m_startTime = lbl_805F1404->m_tickTime;
    sequence->m_tempo = 120.0f;
    sequence->m_messageFlags = flags;
    sequence->m_start = file + 0x28;
    sequence->m_cursor = file + 0x28;
"""
BODY = """    sequence->m_format = *(u16 *)(file + 0x10);
    memset(sequence, 0, sizeof(GcaxSequence));
    sequence->m_division = *(u16 *)(file + 0x1E);
    sequence->m_lastTime = sequence->m_startTime = lbl_805F1404->m_tickTime;
    sequence->m_tempo = 120.0f;
    sequence->m_messageFlags = flags;
    sequence->m_start = file + 0x28;
    sequence->m_cursor = file + 0x28;
}

"""
ANCH = "/* Starts sequence `id` of a sequence bank on the player. */\n"
REPL = {"base": []}
def v(name, sig, call, anchor_old=OLD):
    REPL[name] = [(ANCH, "static inline void SetUpSequence(" + sig + ") {\n" + BODY + ANCH), (anchor_old, "    " + call + ";\n")]
F = "(u8 *)table + (*entry & 0xFFFFFF)"
S = "&player->m_sequence"
v("inl_s_f_fl", "GcaxSequence *sequence, u8 *file, u32 flags", "SetUpSequence(%s, %s, flags)" % (S, F))
v("inl_f_s_fl", "u8 *file, GcaxSequence *sequence, u32 flags", "SetUpSequence(%s, %s, flags)" % (F, S))
v("inl_fl_s_f", "u32 flags, GcaxSequence *sequence, u8 *file", "SetUpSequence(flags, %s, %s)" % (S, F))
v("inl_fl_f_s", "u32 flags, u8 *file, GcaxSequence *sequence", "SetUpSequence(flags, %s, %s)" % (F, S))
v("inl_s_fl_f", "GcaxSequence *sequence, u32 flags, u8 *file", "SetUpSequence(%s, flags, %s)" % (S, F))
v("inl_f_fl_s", "u8 *file, u32 flags, GcaxSequence *sequence", "SetUpSequence(%s, flags, %s)" % (F, S))
# the file a local, the sequence an argument
REPL["inl_file_local_s_f"] = [(ANCH, "static inline void SetUpSequence(GcaxSequence *sequence, u8 *file, u32 flags) {\n" + BODY + ANCH), (OLD, "    file = %s;\n    SetUpSequence(%s, file, flags);\n" % (F, S))]
REPL["inl_file_local_f_s"] = [(ANCH, "static inline void SetUpSequence(u8 *file, GcaxSequence *sequence, u32 flags) {\n" + BODY + ANCH), (OLD, "    file = %s;\n    SetUpSequence(file, %s, flags);\n" % (F, S))]
# the header pointer reused as the file
v("inl_s_hdr", "GcaxSequence *sequence, u8 *file, u32 flags", "SetUpSequence(%s, (u8 *)header, flags)" % S)
v("inl_hdr_s", "u8 *file, GcaxSequence *sequence, u32 flags", "SetUpSequence((u8 *)header, %s, flags)" % S)
# player as the inline's parameter
REPL["inl_player"] = [(ANCH, "static inline void SetUpSequence(GcaxPlayer *player, u8 *file, u32 flags) {\n    GcaxSequence *sequence = &player->m_sequence;\n" + BODY + ANCH), (OLD, "    SetUpSequence(player, %s, flags);\n" % F)]
REPL["inl_player_f_first"] = [(ANCH, "static inline void SetUpSequence(u8 *file, GcaxPlayer *player, u32 flags) {\n    GcaxSequence *sequence = &player->m_sequence;\n" + BODY + ANCH), (OLD, "    SetUpSequence(%s, player, flags);\n" % F)]

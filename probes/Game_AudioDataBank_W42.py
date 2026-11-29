"""Wave 42: fn_801D852C's loop registers (retail: offset r4, entry r5, key r6, found r7).
Values through inline helpers (the key, the entry), the comparison reversed, other loop forms."""
SCORE = ["fn_801D852C__21UnkSoundBank_801D8890Fi"]
H = "UnkSoundBankEntry *UnkSoundBank_801D8890::fn_801D852C(int id) {\n"
B = """    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
"""
HELP = """static inline s32 SoundKey(int id) { return (u16)id; }
static inline UnkSoundBankEntry *EntryAt(UnkSoundBankGroup *g, int i) { return &g->m_entries[i]; }
static inline s32 EntryId(const UnkSoundBankEntry *e) { return e->m_id; }
"""
def v(body, helpers=True):
    r = [(B, body)]
    if helpers:
        r.append((H, HELP + H))
    return r
REPL = {
  "key_inline": v("""    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (SoundKey(id) == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
"""),
  "entry_inline_local": v("""    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = EntryAt(group, i);
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
"""),
  "id_inline": v("""    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == EntryId(entry)) {
            found = entry;
            break;
        }
    }
"""),
  "key_and_entry_inline": v("""    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = EntryAt(group, i);
        if (SoundKey(id) == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
"""),
  "key_inline_local": v("""    s32 key = SoundKey(id);
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
"""),
  "found_ret_in_loop": v("""    s32 key = (u16)id;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        UnkSoundBankEntry *entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""", False),
  "while_loop": v("""    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    int i = 0;
    while (i < group->m_count) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
        i++;
    }
""", False),
  "u32_key_cast": v("""    u32 key = id & 0xFFFF;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if ((s32)key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""", False),
  "int_key_and": v("""    int key = id & 0xFFFF;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (int)entry->m_id) {
            found = entry;
            break;
        }
    }
""", False),
  "entry_ptr_plus": v("""    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = group->m_entries + i;
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""", False),
  "const_entry": v("""    s32 key = (u16)id;
    const UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = (UnkSoundBankEntry *)entry;
            break;
        }
    }
""", False),
  "const_key": v("""    const s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""", False),
}
G = """    UnkSoundBankGroup *group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
"""
REPL.update({
  "found_before_group": [(G + B, """    UnkSoundBankEntry *found = 0;
    UnkSoundBankGroup *group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
    s32 key = (u16)id;
    UnkSoundBankEntry *entry;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""")],
  "key_entry_before_group": [(G + B, """    s32 key;
    UnkSoundBankEntry *entry;
    UnkSoundBankGroup *group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
    key = (u16)id;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""")],
  "entry_before_group": [(G + B, """    UnkSoundBankEntry *entry;
    UnkSoundBankGroup *group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
    s32 key = (u16)id;
    UnkSoundBankEntry *found = 0;
    for (int i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""")],
  "member_find": [(B, "    UnkSoundBankEntry *found = group->Find((u16)id);\n")],
  "member_find_int": [(B, "    UnkSoundBankEntry *found = group->FindI(id);\n")],
})
HDR = {
  "member_find": {"Game/SoundManager.h": [("    /* 0x0 */ s32 m_count;\n", """    UnkSoundBankEntry *Find(s32 key) {
        UnkSoundBankEntry *entry;
        UnkSoundBankEntry *found = 0;
        for (int i = 0; i < m_count; i++) {
            entry = &m_entries[i];
            if (key == (s32)entry->m_id) {
                found = entry;
                break;
            }
        }
        return found;
    }

    /* 0x0 */ s32 m_count;
""")]},
  "member_find_int": {"Game/SoundManager.h": [("    /* 0x0 */ s32 m_count;\n", """    UnkSoundBankEntry *FindI(int id) {
        s32 key = (u16)id;
        UnkSoundBankEntry *entry;
        UnkSoundBankEntry *found = 0;
        for (int i = 0; i < m_count; i++) {
            entry = &m_entries[i];
            if (key == (s32)entry->m_id) {
                found = entry;
                break;
            }
        }
        return found;
    }

    /* 0x0 */ s32 m_count;
""")]},
}
import itertools
FSTART = "UnkSoundBankEntry *UnkSoundBank_801D8890::fn_801D852C(int id) {\n"
OLDF = FSTART + """    UnkSoundBankGroup *group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
""" + B
NEXTF = "UnkSoundBankGroup *UnkSoundBank_801D8890::GetGroup(int id) {"
DD = {"g": "    UnkSoundBankGroup *group;\n", "k": "    s32 key;\n", "e": "    UnkSoundBankEntry *entry;\n",
      "f": "    UnkSoundBankEntry *found;\n", "i": "    int i;\n"}
def mk(order):
    return ("#pragma opt_propagation off\n" + FSTART + "".join(DD[c] for c in order) + """    group = GetGroup(id);
    if (group == 0) {
        return 0;
    }
    key = (u16)id;
    found = 0;
    for (i = 0; i < group->m_count; i++) {
        entry = &group->m_entries[i];
        if (key == (s32)entry->m_id) {
            found = entry;
            break;
        }
    }
""")
for perm in itertools.permutations("gkefi"):
    o = "".join(perm)
    REPL["pd_" + o] = [(OLDF, mk(o)), (NEXTF, "#pragma opt_propagation reset\n" + NEXTF)]

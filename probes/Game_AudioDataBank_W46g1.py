"""Wave 46 (g1): fn_801D852C, read with the allocator trace: the key is a back-end temporary
(v41, hoisted) and the entry a declared local (v36); retail colours the entry first."""
SCORE = ["fn_801D852C__21UnkSoundBank_801D8890Fi"]
NL = chr(10)
LOOP = ("    s32 key = (u16)id;" + NL + "    UnkSoundBankEntry *entry;" + NL + "    UnkSoundBankEntry *found = 0;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL + "        entry = &group->m_entries[i];" + NL +
        "        if (key == (s32)entry->m_id) {" + NL + "            found = entry;" + NL + "            break;" + NL + "        }" + NL + "    }" + NL)
def loop(body):
    return [(LOOP, body)]
REPL = {
    "noentry": loop("    s32 key = (u16)id;" + NL + "    UnkSoundBankEntry *found = 0;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL +
        "        if (key == (s32)group->m_entries[i].m_id) {" + NL + "            found = &group->m_entries[i];" + NL + "            break;" + NL + "        }" + NL + "    }" + NL),
    "nokey_noentry": loop("    UnkSoundBankEntry *found = 0;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL +
        "        if ((s32)(u16)id == (s32)group->m_entries[i].m_id) {" + NL + "            found = &group->m_entries[i];" + NL + "            break;" + NL + "        }" + NL + "    }" + NL),
    "nokey": loop("    UnkSoundBankEntry *entry;" + NL + "    UnkSoundBankEntry *found = 0;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL + "        entry = &group->m_entries[i];" + NL +
        "        if ((s32)(u16)id == (s32)entry->m_id) {" + NL + "            found = entry;" + NL + "            break;" + NL + "        }" + NL + "    }" + NL),
}
FN = "UnkSoundBankEntry *UnkSoundBank_801D8890::fn_801D852C(int id) {"
END = "bool UnkSoundBank_801D8890::fn_801D8600"
def prag(*ps):
    r = []
    for p in ps:
        r += [(FN, "#pragma " + p + NL + FN)]
    return r + [(END, "#pragma opt_propagation reset" + NL + "#pragma opt_common_subs reset" + NL + "#pragma opt_loop_invariants reset" + NL + END)]
KE = loop("    UnkSoundBankEntry *entry;" + NL + "    s32 key = (u16)id;" + NL + "    UnkSoundBankEntry *found = 0;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL + "        entry = &group->m_entries[i];" + NL +
        "        if (key == (s32)entry->m_id) {" + NL + "            found = entry;" + NL + "            break;" + NL + "        }" + NL + "    }" + NL)
EF = loop("    UnkSoundBankEntry *found = 0;" + NL + "    UnkSoundBankEntry *entry;" + NL + "    s32 key = (u16)id;" + NL +
        "    for (int i = 0; i < group->m_count; i++) {" + NL + "        entry = &group->m_entries[i];" + NL +
        "        if (key == (s32)entry->m_id) {" + NL + "            found = entry;" + NL + "            break;" + NL + "        }" + NL + "    }" + NL)
for nm, ps in {"p": ("opt_propagation off",), "c": ("opt_common_subs off",), "l": ("opt_loop_invariants off",), "pc": ("opt_propagation off", "opt_common_subs off"), "pl": ("opt_propagation off", "opt_loop_invariants off"), "cl": ("opt_common_subs off", "opt_loop_invariants off"), "pcl": ("opt_propagation off", "opt_common_subs off", "opt_loop_invariants off")}.items():
    REPL["base_" + nm] = prag(*ps)
    REPL["ke_" + nm] = prag(*ps) + KE
    REPL["ef_" + nm] = prag(*ps) + EF
for kn, kd in {"and": "s32 key = id & 0xFFFF;", "intu16": "int key = (u16)id;", "u16": "u16 key = id;", "u32and": "u32 key = id & 0xFFFF;"}.items():
    for nm, ps in {"p": ("opt_propagation off",), "pc": ("opt_propagation off", "opt_common_subs off"), "n": ()}.items():
        REPL["ke_" + kn + "_" + nm] = prag(*ps) + [(a, b.replace("    s32 key = (u16)id;", "    " + kd)) for a, b in KE]

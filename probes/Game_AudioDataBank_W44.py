"""Wave 44: fn_801D852C's search as an inline finder, with every declaration order of its locals
(in an expansion GC/2.7 gives the later-declared local the lower register, measured in
Game/UnkClumpFade_80038120 this wave). Retail: offset r4, entry r5, key r6, found r7."""
import itertools
SCORE = ["fn_801D852C__21UnkSoundBank_801D8890Fi"]
F = "UnkSoundBankEntry *UnkSoundBank_801D8890::fn_801D852C(int id) {\n"
OLD = """    s32 key = (u16)id;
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
D = {"k": "    s32 key;\n", "e": "    UnkSoundBankEntry *entry;\n", "f": "    UnkSoundBankEntry *found;\n", "i": "    int i;\n"}
def finder(order, sig, keyinit, cmp="key == (s32)entry->m_id"):
    return "inline UnkSoundBankEntry *FindEntry(%s) {\n%s%s    found = 0;\n    for (i = 0; i < group->m_count; i++) {\n        entry = &group->m_entries[i];\n        if (%s) {\n            found = entry;\n            break;\n        }\n    }\n    return found;\n}\n\n" % (sig, "".join(D[c] for c in order), keyinit, cmp)
REPL = {}
for order in itertools.permutations("kefi"):
    o = "".join(order)
    REPL["id_" + o] = [(F, finder(o, "UnkSoundBankGroup *group, int id", "    key = (u16)id;\n") + F), (OLD, "    UnkSoundBankEntry *found = FindEntry(group, id);\n")]
for order in itertools.permutations("efi"):
    o = "".join(order)
    REPL["key_" + o] = [(F, finder(o, "UnkSoundBankGroup *group, s32 key", "") + F), (OLD, "    UnkSoundBankEntry *found = FindEntry(group, (u16)id);\n")]
    REPL["u16_" + o] = [(F, finder(o, "UnkSoundBankGroup *group, u16 key", "") + F), (OLD, "    UnkSoundBankEntry *found = FindEntry(group, id);\n")]

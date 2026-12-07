"""Wave 55 (agent G3): fn_8043CA7C's set-up statements in every order, the sample address split
(table + offset, then += index * 80) or whole."""
import itertools
SCORE = ["fn_8043CA7C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
S = {
 "curve": "    curve = first + r[5] * 0x80;",
 "player": "    player = voice->m_group->m_owner;",
 "sample": "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);",
 "hchannel": "    channel = voice->m_group->m_channel;",
}
OLD = NL.join([S["curve"], S["player"], S["sample"], S["hchannel"]])
SPLIT = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);" + NL + "    sample += *(u32 *)region * sizeof(GcaxSample);"
REPL = {}
for perm in itertools.permutations(S):
    for sp in (0, 1):
        lines = [SPLIT if (k == "sample" and sp) else S[k] for k in perm]
        REPL["%s%s" % ("".join(k[0] for k in perm), "_s" if sp else "")] = [(OLD, NL.join(lines))]

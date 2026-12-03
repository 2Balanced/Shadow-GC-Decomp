# Wave 51 (agent M8): fn_8043CA7C's set-up statement order (opt_common_subs off).
import itertools
SCORE = ["fn_8043CA7C"]
H0 = ("    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);\n"
      "    player = voice->m_group->m_owner;\n    channel = voice->m_group->m_channel;\n    curve = first + r[5] * 0x80;\n")
ST = {
 "s": "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);\n    sample += *(u32 *)region * sizeof(GcaxSample);\n",
 "S": "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);\n",
 "p": "    player = voice->m_group->m_owner;\n",
 "c": "    channel = voice->m_group->m_channel;\n",
 "v": "    curve = first + r[5] * 0x80;\n",
}
REPL = {}
for sk in "sS":
    for p in itertools.permutations(sk + "pcv"):
        REPL["".join(p)] = [(H0, "".join(ST[x] for x in p))]

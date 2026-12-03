# Wave 51 (agent M8): fn_8043CA7C's set-up block (opt_common_subs off).
SCORE = ["fn_8043CA7C"]
H0 = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);\n"
V0 = "    if (velocity < r[6]) {\n        velocity = r[6];\n    }\n"
HV = {
 "a": "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);\n    sample += *(u32 *)region * sizeof(GcaxSample);\n",
 "b": "    sample = ((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)region * sizeof(GcaxSample);\n",
 "c": "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)r * sizeof(GcaxSample);\n",
 "d": "    sample = (u8 *)((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)region);\n",
 "e": "    sample = (u8 *)&((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)))[*(u32 *)region];\n",
}
VV = {
 "": V0,
 "R": "    if (velocity < ((u8 *)region)[6]) {\n        velocity = ((u8 *)region)[6];\n    }\n",
}
REPL = {}
for hk, h in HV.items():
    for vk, v in VV.items():
        REPL[hk + vk] = [(H0, h), (V0, v)]
REPL["R"] = [(V0, VV["R"])]

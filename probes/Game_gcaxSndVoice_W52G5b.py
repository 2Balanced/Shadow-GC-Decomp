"""Wave 52 (agent G5): fn_8043CA7C's set-up block (sample address spellings, read order)."""
SCORE = ["fn_8043CA7C"]
S = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);\n"
REPL = {
 "base": [],
 "pluseq": [(S, "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);\n    sample += *(u32 *)region * sizeof(GcaxSample);\n")],
 "paren": [(S, "    sample = ((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)region * sizeof(GcaxSample);\n")],
 "arr": [(S, "    sample = (u8 *)&((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)))[*(u32 *)region];\n")],
 "arr2": [(S, "    sample = (u8 *)((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)region);\n")],
 "idxr": [(S, "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)r * sizeof(GcaxSample);\n")],
}

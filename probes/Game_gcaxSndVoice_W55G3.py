"""Wave 55 (agent G3): fn_8043CA7C's sample address in retail's association ((table + offset) + index * 80)."""
SCORE = ["fn_8043CA7C"]
OLD = "sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);"
REPL = {
 "base": [],
 "a": [(OLD, "sample = (u8 *)table + (*(u32 *)region * sizeof(GcaxSample) + GCAX_REF_OFFSET(table->field_0x0));")],
 "b": [(OLD, "sample = (u8 *)table + (GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample));")],
 "c": [(OLD, "sample = *(u32 *)region * sizeof(GcaxSample) + ((u8 *)table + GCAX_REF_OFFSET(table->field_0x0));")],
 "d": [(OLD, "sample = (u8 *)table + (*(u32 *)region * sizeof(GcaxSample) + (table->field_0x0 & 0xFFFFFF));")],
 "e": [(OLD, "sample = (u8 *)table + (*(u32 *)region * 0x50 + GCAX_REF_OFFSET(table->field_0x0));")],
}
REPL = {"base": []}
REPL["f"] = [(OLD, "sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0);\n    sample += *(u32 *)region * sizeof(GcaxSample);")]
REPL["g"] = [(OLD, "sample = (u8 *)&((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)))[*(u32 *)region];")]
REPL["h"] = [(OLD, "sample = (u8 *)((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)region);")]
REPL["i"] = [(OLD, "sample = (u8 *)((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + *(u32 *)r);")]
REPL["j"] = [(OLD, "sample = (u8 *)((GcaxSample *)((u8 *)table + GCAX_REF_OFFSET(table->field_0x0)) + region->field_0x0);")]

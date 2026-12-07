"""Wave 53 (agent G4): fn_8043CA7C's sample address: the bank's table offset added first (retail: table + offset, then + index * 0x50)."""
SCORE = ["fn_8043CA7C"]
S = "    sample = (u8 *)table + GCAX_REF_OFFSET(table->field_0x0) + *(u32 *)region * sizeof(GcaxSample);\n"
O = "GCAX_REF_OFFSET(table->field_0x0)"
I = "*(u32 *)region * sizeof(GcaxSample)"
REPL = {"base": []}
REPL["u32"] = [(S, "    sample = (u8 *)((u32)table + %s + %s);\n" % (O, I))]
REPL["u32b"] = [(S, "    sample = (u8 *)(%s + (u32)table + %s);\n" % (O, I))]
REPL["three"] = [(S, "    sample = (u8 *)table;\n    sample += %s;\n    sample += %s;\n" % (O, I))]
REPL["offfirst"] = [(S, "    sample = %s + (u8 *)table + %s;\n" % (O, I))]
REPL["idxfirst"] = [(S, "    sample = %s + ((u8 *)table + %s);\n" % (I, O))]
REPL["idxfirst2"] = [(S, "    sample = %s + (%s + (u8 *)table);\n" % (I, O))]
REPL["arrp"] = [(S, "    sample = (u8 *)&((GcaxSample *)(%s + (u8 *)table))[*(u32 *)region];\n" % O)]
REPL["ptrv"] = [("    u8 *sample;\n", "    u8 *sample;\n    GcaxSample *samples;\n"), (S, "    samples = (GcaxSample *)((u8 *)table + %s);\n    sample = (u8 *)&samples[*(u32 *)region];\n" % O)]
REPL["ptrv2"] = [("    u8 *sample;\n", "    u8 *sample;\n    GcaxSample *samples;\n"), (S, "    samples = (GcaxSample *)((u8 *)table + %s);\n    sample = (u8 *)(samples + *(u32 *)region);\n" % O)]
REPL["idxv"] = [("    u8 *sample;\n", "    u8 *sample;\n    u32 si;\n"), (S, "    si = *(u32 *)region;\n    sample = (u8 *)table + %s + si * sizeof(GcaxSample);\n" % O)]

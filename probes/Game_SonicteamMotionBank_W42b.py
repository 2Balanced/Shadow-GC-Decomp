"""Wave 42: fn_80413318 after the event offset's branch (retail: entry r31; GC/2.7 puts it below
the parameter): entry assigned in the condition, initialised, or through a cast local."""
SCORE = ["fn_80413318"]
A = """            entry = (MotionBankEntry *)fn_80411134(1, nameLength + dataLength + eventLength + 0x40);
            if (entry == 0) {
                return;
            }
"""
DH = """void fn_80413318(u16 id) {
    MotionBankEntry *entry;
"""
REPL = {
    "in_cond": [(A, """            if ((entry = (MotionBankEntry *)fn_80411134(1, nameLength + dataLength + eventLength + 0x40)) == 0) {
                return;
            }
""")],
    "init0": [(DH, "void fn_80413318(u16 id) {\n    MotionBankEntry *entry = 0;\n")],
    "voidptr": [(A, """            void *memory = fn_80411134(1, nameLength + dataLength + eventLength + 0x40);
            entry = (MotionBankEntry *)memory;
            if (entry == 0) {
                return;
            }
""")],
    "notcond": [(A, """            entry = (MotionBankEntry *)fn_80411134(1, nameLength + dataLength + eventLength + 0x40);
            if (!entry) {
                return;
            }
""")],
}

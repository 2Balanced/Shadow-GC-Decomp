"""Wave 54 (R2): fn_8044F9E4, the list records' address as a local of its own (retail colours the
end sum before it)."""
SCORE = ["fn_8044F9E4"]
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n"
L1 = "    base = instData + headerSize;\n    lists = (R2DisplayList *)base;\n    end = (u32)base + listsSize;\n"
L2 = "    base = instData + headerSize;\n    lists = (R2DisplayList *)base;\n    end = (u32)(base + listsSize);\n"
D0 = "    u16 *slots;\n"
REPL = {}
for pos, (a, b) in {"last": (D0, D0 + "    u8 *base;\n"), "first": ("    SkinArrays arrays;\n", "    u8 *base;\n    SkinArrays arrays;\n"),
                    "bend": ("    u32 end;\n", "    u8 *base;\n    u32 end;\n"), "aend": ("    u32 end;\n", "    u32 end;\n    u8 *base;\n")}.items():
    REPL["1" + pos] = [(L0, L1), (a, b)]
    REPL["2" + pos] = [(L0, L2), (a, b)]

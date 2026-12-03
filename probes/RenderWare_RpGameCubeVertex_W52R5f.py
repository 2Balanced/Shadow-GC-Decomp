"""Wave 52 (R5): fn_80465CDC prologue - a copy the allocator deletes in the entry block (second pass)."""
SCORE = ["fn_80465CDC"]
A = "u16 **fn_80465CDC(RpGCIndexRemap *remaps"
H = """static inline u32 RowBytes(u32 n) {
    return n * sizeof(u16);
}

static inline u16 **AllocRows(u32 size) {
    return (u16 **)RwMalloc(size, 0x3050D);
}

"""
RS = "    rowSize = numIndices * sizeof(u16);\n"
AL = "    rows = (u16 **)RwMalloc(count * sizeof(u16 *) + count * rowSize, 0x3050D);\n"
REPL = {
 "rowbytes": [(A, H + A), (RS, "    rowSize = RowBytes(numIndices);\n")],
 "allocrows": [(A, H + A), (AL, "    rows = AllocRows(count * sizeof(u16 *) + count * rowSize);\n")],
 "both": [(A, H + A), (RS, "    rowSize = RowBytes(numIndices);\n"), (AL, "    rows = AllocRows(count * sizeof(u16 *) + count * rowSize);\n")],
 "voidp": [(AL, "    rows = RwMalloc(count * sizeof(u16 *) + count * rowSize, 0x3050D);\n")],
 "s32rs": [("    u32 rowSize;\n", "    s32 rowSize;\n")],
 "castrs": [(RS, "    rowSize = (u16)numIndices * sizeof(u16);\n")],
 "intmul": [(RS, "    rowSize = (int)numIndices * sizeof(u16);\n")],
}
REPL = {
 "mask": [(RS, "    rowSize = (numIndices & 0x7FFFFFFF) * sizeof(u16);\n")],
 "maskshift": [(RS, "    rowSize = (numIndices & 0x7FFFFFFF) << 1;\n")],
 "s16": [(RS, "    rowSize = (u32)(s32)numIndices * sizeof(u16);\n")],
}

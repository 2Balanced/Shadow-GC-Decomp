"""Wave 51 (R1): fn_80450938's list cursor (retail steps it after the strength-reduced mesh
offset: a strength-reduced &lists[i] of its own, with no lists variable)."""
SCORE = ["fn_80450938"]
A = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)lists + listsSize;\n"
B = "        fn_8046B0E0((u8 *)lists, i, listSize, data);\n"
C = "        fn_8046E594(desc, (u8 *)lists, (u32 *)indices,\n"
D = "        lists++;\n"
L = "((R2DisplayList *)(instData + headerSize))"
REPL = {
 "nolists": [(A, "    end = (u32)(instData + headerSize) + listsSize;\n"), (B, "        fn_8046B0E0((u8 *)&%s[i], i, listSize, data);\n" % L), (C, "        fn_8046E594(desc, (u8 *)&%s[i], (u32 *)indices,\n" % L), (D, "")],
 "nolists2": [(A, "    end = (u32)(R2DisplayList *)(instData + headerSize) + listsSize;\n"), (B, "        fn_8046B0E0((u8 *)(%s + i), i, listSize, data);\n" % L), (C, "        fn_8046E594(desc, (u8 *)(%s + i), (u32 *)indices,\n" % L), (D, "")],
 "listsidx": [(B, "        fn_8046B0E0((u8 *)&lists[i], i, listSize, data);\n"), (C, "        fn_8046E594(desc, (u8 *)&lists[i], (u32 *)indices,\n"), (D, "")],
}

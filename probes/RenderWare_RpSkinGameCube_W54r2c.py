"""Wave 54 (R2): fn_8044F9E4, spellings of the list records' address and the end sum (retail adds
the header size into a temporary, sums the end from it and copies it into the lists register)."""
SCORE = ["fn_8044F9E4"]
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n"
V = {
 "a": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = listsSize + (u32)(instData + headerSize);\n",
 "b": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)((u8 *)header + headerSize) + listsSize;\n",
 "c": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)lists + listsSize;\n",
 "d": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n",
 "e": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(lists) + listsSize;\n    lists = lists;\n",
 "f": "    end = (u32)(instData + headerSize) + listsSize;\n    lists = (R2DisplayList *)(instData + headerSize);\n",
 "g": "    end = (u32)(instData + headerSize);\n    lists = (R2DisplayList *)end;\n    end += listsSize;\n",
 "h": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)((u8 *)lists + listsSize);\n",
 "i": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n",
 "j": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)((u8 *)header + headerSize) + listsSize;\n",
}
REPL = {k: [(L0, v)] for k, v in V.items()}

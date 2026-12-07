"""Wave 54 (R2): fn_8044F9E4, more spellings around `end = instData + headerSize + listsSize`."""
SCORE = ["fn_8044F9E4"]
L0 = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize) + listsSize;\n"
V = {
 "d1": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n",
 "d2": "    lists = (R2DisplayList *)(headerSize + instData);\n    end = (u32)(headerSize + instData + listsSize);\n",
 "d3": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)instData + headerSize + listsSize;\n",
 "d4": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(&instData[headerSize] + listsSize);\n",
 "d5": "    lists = (R2DisplayList *)&instData[headerSize];\n    end = (u32)&instData[headerSize + listsSize];\n",
 "d6": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)((u8 *)header + headerSize + listsSize);\n",
 "d7": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)(instData + headerSize + listsSize);\n",
 "d8": "    lists = (R2DisplayList *)(instData + headerSize);\n    data = instData + headerSize + listsSize;\n    end = (u32)data;\n",
 "d9": "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)(instData + headerSize + listsSize + 31);\n",
}
REPL = {k: [(L0, v)] for k, v in V.items()}
REPL["d9"].append(("    data = (u8 *)((end + 31) & ~31);\n    skin = fn_8044CCAC", "    data = (u8 *)(end & ~31);\n    skin = fn_8044CCAC"))

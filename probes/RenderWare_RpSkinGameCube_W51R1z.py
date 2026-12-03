"""Wave 51 (R1): fn_8044F9E4: the list block's address (retail adds into a temporary and copies
it into the variable, mr r15,r5)."""
SCORE = ["fn_8044F9E4"]
L = "    lists = (R2DisplayList *)(instData + headerSize);\n    end = (u32)lists + listsSize;\n"
V = {
 "hdr": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)lists + listsSize;\n",
 "u32": "    lists = (R2DisplayList *)((u32)instData + headerSize);\n    end = (u32)lists + listsSize;\n",
 "idx": "    lists = (R2DisplayList *)&instData[headerSize];\n    end = (u32)lists + listsSize;\n",
 "void": "    lists = (void *)(instData + headerSize);\n    end = (u32)lists + listsSize;\n",
 "hdrnoend": "    lists = (R2DisplayList *)((u8 *)header + headerSize);\n    end = (u32)lists + listsSize;\n",
}
REPL = {k: [(L, v)] for k, v in V.items()}
REPL["hdr_dl"] = [(L, V["hdr"]), ("        fn_8046B0E0((u8 *)&lists[i], i, listSize, data);\n", "        fn_8046B0E0((u8 *)(lists + i), i, listSize, data);\n")]

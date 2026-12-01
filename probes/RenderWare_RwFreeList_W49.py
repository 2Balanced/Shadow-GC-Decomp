"""Wave 49 (r1): fn_8047FDB0 operand order of the first entry's sum (add r7,r9,r7)."""
SCORE = ["fn_8047FDB0"]
OLD = "                            a7 = base + a7;\n"
V = {
 "swap": "                            a7 = a7 + base;\n",
 "pe": "                            a7 += base;\n",
 "ptr": "                            a7 = (u32)((u8 *)base + a7);\n",
 "ptr2": "                            a7 = (u32)(a7 + (u8 *)base);\n",
 "idx": "                            a7 = (u32)&((u8 *)base)[a7];\n",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
REPL["bptr"] = [("    u32 base;\n", "    u8 *base;\n"), ("base = (u32)block + heapSize;", "base = (u8 *)block + heapSize;"),
                (OLD, "                            a7 = (u32)(base + a7);\n")]
REPL["bptr2"] = [("    u32 base;\n", "    u8 *base;\n"), ("base = (u32)block + heapSize;", "base = (u8 *)block + heapSize;"),
                (OLD, "                            a7 = (u32)&base[a7];\n")]
LT = [("#pragma opt_propagation off\n/* RwFreeListAlloc", "#pragma opt_propagation off\n#pragma opt_lifetimes off\n/* RwFreeListAlloc"),
      ("#pragma opt_propagation reset\n/* RwFreeListFree", "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n/* RwFreeListFree")]
for k in list(REPL):
    REPL[k + "_lt"] = REPL[k] + LT
REPL["lt"] = LT

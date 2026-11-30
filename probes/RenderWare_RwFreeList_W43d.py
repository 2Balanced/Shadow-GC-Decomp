# Wave 43: RwFreeListForAllUsed (fn_804800DC): spellings of the first entry's address in the
# callback's argument.
SCORE = ["fn_804800DC"]
OLD = "                        callBack((void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) + freeList->entrySize * n),"
ENTRY = {
 "m0": "(((u32)(block) + (heapSize) + sizeof(R5Link) + (freeList->alignment) - 1) & ~((freeList->alignment) - 1))",
 "e0": "BLOCKENTRIES(block, heapSize, freeList->alignment)",
 "e3": "(((u32)block + sizeof(R5Link) + heapSize + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e7": "(((u32)((u8 *)(block + 1) + heapSize) + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e8": "((((u32)block + sizeof(R5Link) + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e12": "(((u32)block + heapSize + (sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e13": "(((u32)block + (heapSize + sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1))",
}
REPL = {k: [(OLD, "                        callBack((void *)(" + v + " + freeList->entrySize * n),")] for k, v in ENTRY.items()}
BS = chr(92)
MAC_CUR = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + (alignment) + sizeof(R5Link) - 1) & ~((alignment) - 1))"
MAC_13 = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + ((heapSize) + sizeof(R5Link) + (alignment) - 1)) & ~((alignment) - 1))"
SCORE = ["fn_804800DC", "fn_8047FDB0"]
REPL["all13"] = [(MAC_CUR, MAC_13)]
REPL["cur"] = []

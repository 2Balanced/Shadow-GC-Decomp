"""Wave 47 (r1): fn_8047FDB0 first-entry reassociation, local alignment + pragmas."""
SCORE = ["fn_8047FDB0"]
OLD = """                        entry = (void *)(((((u32)block + heapSize) + (freeList->alignment + 7)) &
                                          ~(freeList->alignment - 1)) +
                                         freeList->entrySize * ((i << 3) + bit));"""
V = {
 "loc": """                        {
                            u32 a = freeList->alignment;
                            entry = (void *)(((((u32)block + heapSize) + (a + 7)) & ~(a - 1)) +
                                             freeList->entrySize * ((i << 3) + bit));
                        }""",
 "loc2": """                        {
                            u32 a7 = freeList->alignment + 7;
                            entry = (void *)(((((u32)block + heapSize) + a7) & ~(freeList->alignment - 1)) +
                                             freeList->entrySize * ((i << 3) + bit));
                        }""",
 "loc3": """                        {
                            u32 a7 = freeList->alignment + 7;
                            u32 b = (u32)block + heapSize;
                            entry = (void *)(((b + a7) & ~(freeList->alignment - 1)) +
                                             freeList->entrySize * ((i << 3) + bit));
                        }""",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    for p in ["opt_propagation off", "opt_common_subs off", "opt_loop_invariants off", "opt_lifetimes off", "opt_dead_assignments off"]:
        pn = p.split()[0]
        REPL[k + "_" + pn] = [(OLD, v), ("/* RwFreeListAlloc: the first free entry", "#pragma " + p + "\n/* RwFreeListAlloc: the first free entry"),
                              ("/* RwFreeListFree: clears", "#pragma " + pn + " reset\n/* RwFreeListFree: clears")]

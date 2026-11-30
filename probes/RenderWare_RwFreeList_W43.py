# Wave 43: RwFreeListAlloc (fn_8047FDB0): the first entry's address spellings x the heap loop's
# increments.
import itertools, os
SCORE = ["fn_8047FDB0"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
MAC_OLD = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + sizeof(R5Link) + (alignment) - 1) & ~((alignment) - 1))"
assert MAC_OLD in _src, "mac"
MACS = {
 "m0": MAC_OLD,
 "m1": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)((u8 *)((block) + 1) + (heapSize)) + (alignment) - 1) & ~((alignment) - 1))",
 "m2": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)((block) + 1) + (heapSize) + (alignment) - 1) & ~((alignment) - 1))",
 "m3": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + sizeof(R5Link) + (heapSize) + (alignment) - 1) & ~((alignment) - 1))",
 "m4": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + ((heapSize) + sizeof(R5Link) + (alignment) - 1)) & ~((alignment) - 1))",
}
LOOP_OLD = "        for (i = 0; i < heapSize; i++, heap++, index += 8) {"
LOOPS = {
 "l0": LOOP_OLD,
 "l1": "        for (i = 0; i < heapSize; index += 8, i++, heap++) {",
 "l2": "        for (i = 0; i < heapSize; i++, index += 8, heap++) {",
 "l3": "        for (i = 0; i < heapSize; heap++, index += 8, i++) {",
}
REPL = {}
for mk, m in MACS.items():
    for lk, l in LOOPS.items():
        REPL["%s_%s" % (mk, lk)] = [(MAC_OLD, m), (LOOP_OLD, l)]

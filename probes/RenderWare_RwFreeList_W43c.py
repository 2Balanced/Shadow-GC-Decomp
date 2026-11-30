# Wave 43: RwFreeListAlloc (fn_8047FDB0): the heap bytes indexed by the byte counter (retail keeps
# the counter), the new block's first entry as block + heap size + alignment + link - 1, and spellings
# of the search's entry address and of the new block's size.
import itertools, os
SCORE = ["fn_8047FDB0"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
MAC_OLD = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + sizeof(R5Link) + (alignment) - 1) & ~((alignment) - 1))"
MAC_F = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + (alignment) + sizeof(R5Link) - 1) & ~((alignment) - 1))"
HEAD = "void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {"
_a = _src.index(HEAD)
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
ENTRY = {
 "e0": "BLOCKENTRIES(block, heapSize, freeList->alignment)",
 "e1": "(((u32)block + heapSize + (freeList->alignment + sizeof(R5Link) - 1)) & ~(freeList->alignment - 1))",
 "e2": "((((u32)block + heapSize) + freeList->alignment + sizeof(R5Link) - 1) & ~(freeList->alignment - 1))",
 "e3": "(((u32)block + sizeof(R5Link) + heapSize + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e4": "(((u32)(heap - i) + heapSize + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e5": "(((u32)block + heapSize + sizeof(R5Link) + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e6": "(((u32)block + (heapSize + sizeof(R5Link)) + freeList->alignment - 1) & ~(freeList->alignment - 1))",
 "e7": "(((u32)((u8 *)(block + 1) + heapSize) + freeList->alignment - 1) & ~(freeList->alignment - 1))",
}
SIZE_OLD = "            heapSize + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment + sizeof(R5Link) - 1,"
SIZES = {
 "z0": SIZE_OLD,
 "z1": "            sizeof(R5Link) + heapSize + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment - 1,",
 "z2": "            heapSize + sizeof(R5Link) + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment - 1,",
}
def body(ek, zk):
    return HEAD + """
    u32 heapSize = freeList->heapSize;
    R5Link *block = freeList->blockList.next;
    void *entry = 0;

    while (block != &freeList->blockList && entry == 0) {
        u8 *heap = (u8 *)(block + 1);
        u32 i;
        u32 left = freeList->entriesPerBlock;

        for (i = 0; i < heapSize; i++) {
            u8 bits = heap[i];

            if (bits != 0xFF) {
                u32 bit;

                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    u8 mask = 0x80 >> bit;

                    if (!(bits & mask)) {
                        heap[i] = mask | bits;
                        entry = (void *)(""" + ENTRY[ek] + """ +
                                         freeList->entrySize * (i * 8 + bit));
                        break;
                    }
                }
            } else {
                left -= 8;
            }
            if (entry != 0) {
                break;
            }
        }
        block = block->next;
    }
""" + OLD[OLD.index("    if (entry == 0) {\n        u8 *heap;"):].replace(SIZE_OLD, SIZES[zk])
REPL = {}
for ek in ENTRY:
    for zk in SIZES:
        REPL["%s_%s" % (ek, zk)] = [(MAC_OLD, MAC_F), (OLD, body(ek, zk))]
ENTRY2 = {
 "e8": "((((u32)block + sizeof(R5Link) + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e9": "((((u32)block + heapSize + sizeof(R5Link)) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e10": "((((u32)(block + 1) + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e11": "(((u32)((u8 *)(block + 1) + heapSize) + (freeList->alignment - 1)) & ~(freeList->alignment - 1))",
 "e12": "(((u32)block + heapSize + (sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1))",
}
ENTRY.update(ENTRY2)
MAC2 = {
 "n0": MAC_F,
 "n1": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    ((((u32)(block) + sizeof(R5Link) + (heapSize)) + ((alignment) - 1)) & ~((alignment) - 1))",
 "n2": "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)((u8 *)((block) + 1) + (heapSize)) + ((alignment) - 1)) & ~((alignment) - 1))",
}
for ek in ENTRY2:
    for nk, nm in MAC2.items():
        REPL["%s_%s_z1" % (ek, nk)] = [(MAC_OLD, nm), (OLD, body(ek, "z1"))]
for nk, nm in MAC2.items():
    REPL["e0_%s_z1" % nk] = [(MAC_OLD, nm), (OLD, body("e0", "z1"))]

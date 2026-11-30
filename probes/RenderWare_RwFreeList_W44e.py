# Wave 44: RwFreeListAlloc (fn_8047FDB0): retail keeps the search's block (r28) and the list's end
# (r29) in the saved registers that the new block (r29) and its bitmap (r28) take after the
# allocation: one variable for each pair, in both declaration orders, the end written in the loop
# or once.
import os, itertools
SCORE = ["fn_8047FDB0"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
def fn(order, endloop, pair):
    # pair "x": a = search block / heap, b = end / new block; "s": a = search block / new block, b = end / heap
    D = {"h": "    u32 heapSize = freeList->heapSize;\n", "a": "    R5Link *a;\n", "b": "    R5Link *b;\n", "e": "    void *entry = 0;\n"}
    NB, HP = ("b", "a") if pair == "x" else ("a", "b")
    t = "void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {\n" + "".join(D[k] for k in order) + "\n    a = freeList->blockList.next;\n    b = &freeList->blockList;\n"
    t += """    while (a != b && entry == 0) {
        u8 *heap = (u8 *)(a + 1);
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
                        entry = (void *)(BLOCKENTRIES(a, heapSize, freeList->alignment) +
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
        a = a->next;
""" + ("        b = &freeList->blockList;\n" if endloop else "") + """    }
    if (entry == 0) {
        NB = (R5Link *)RWSRCGLOBAL(rwmalloc)(
            sizeof(R5Link) + heapSize + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment - 1,
            hint);
        if (NB == 0) {
            return 0;
        }
        HP = NB + 1;
        memset(HP, 0, heapSize);
        NB->next = freeList->blockList.next;
        NB->prev = &freeList->blockList;
        freeList->blockList.next->prev = NB;
        freeList->blockList.next = NB;
        *(u8 *)HP = 0x80;
        entry = (void *)BLOCKENTRIES(NB, heapSize, freeList->alignment);
    }
    return entry;
}
""".replace("NB", NB).replace("HP", HP)
    return t
REPL = {}
for order in ("habe", "hbae", "abhe", "bahe", "heab", "heba", "ehab", "ehba"):
    for endloop in (0, 1):
        for pair in "xs":
            REPL["%s_l%d_%s" % (order, endloop, pair)] = [(OLD, fn(order, endloop, pair))]

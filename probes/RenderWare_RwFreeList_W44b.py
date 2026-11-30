# Wave 44: RwFreeListFree (fn_8047FF50): the bit's byte and position as retail forms them
# (index >> 3, index - (byte << 3), the mask inverted as a byte), the used count in an inline
# helper (retail copies the count's zero into the index), the list's end in a variable.
import os, itertools
SCORE = ["fn_8047FF50"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("R5FreeList *fn_8047FF50(R5FreeList *freeList, void *entry) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
HELP = """static u32 BlockUsedBytes(const u8 *heap, u32 heapSize) {
    u32 used = 0;
    u32 i;

    for (i = 0; i < heapSize; i++) {
        used += heap[i];
    }
    return used;
}

"""
BIT = {
 "a": "            heap[index >> 3] &= ~(u8)(0x80 >> (index & 7));\n",
 "b": "            {\n                u32 byte = index >> 3;\n                u32 bit = index - (byte << 3);\n                u8 mask = 0x80 >> bit;\n\n                heap[byte] &= (u8)~mask;\n            }\n",
 "c": "            {\n                u32 byte = index >> 3;\n                u32 bit = index - (byte << 3);\n\n                heap[byte] &= ~(u8)(0x80 >> bit);\n            }\n",
 "d": "            {\n                u32 byte = index / 8;\n                u32 bit = index - byte * 8;\n                u8 mask = (u8)(0x80 >> bit);\n\n                heap[byte] = heap[byte] & (u8)~mask;\n            }\n",
 "e": "            {\n                u32 bit = index - (index & ~7);\n                u8 mask = (u8)(0x80 >> bit);\n\n                heap[index >> 3] &= (u8)~mask;\n            }\n",
 "f": "            {\n                u8 mask = (u8)(0x80 >> (index - (index & ~7)));\n\n                mask = ~mask;\n                heap[index >> 3] &= mask;\n            }\n",
}
def fn(bit, helper, end):
    loop = {0: "    for (block = freeList->blockList.next; block != &freeList->blockList; block = block->next) {\n",
            1: "    end = &freeList->blockList;\n    for (block = freeList->blockList.next; block != end; block = block->next) {\n"}[end]
    cnt = ("                if (BlockUsedBytes(heap, heapSize) == 0) {\n" if helper else
           "                u32 used = 0;\n                u32 i;\n\n                for (i = 0; i < heapSize; i++) {\n                    used += heap[i];\n                }\n                if (used == 0) {\n")
    return (HELP if helper else "") + """R5FreeList *fn_8047FF50(R5FreeList *freeList, void *entry) {
    u32 heapSize = freeList->heapSize;
    R5Link *block;
""" + ("    R5Link *end;\n" if end else "") + "\n" + loop + """        u8 *first = (u8 *)block + heapSize + sizeof(R5Link);

        if ((u8 *)entry >= first && (u8 *)entry <= first + freeList->entriesPerBlock * freeList->entrySize) {
            u32 index = ((u8 *)entry - first) / freeList->entrySize;
            u8 *heap = (u8 *)(block + 1);

""" + BIT[bit] + """            if (freeList->flags & 2) {
""" + cnt + """                    block->prev->next = block->next;
                    block->next->prev = block->prev;
                    RWSRCGLOBAL(rwfree)(block);
                }
            }
            return freeList;
        }
    }
    return 0;
}
"""
REPL = {}
for bit, helper, end in itertools.product(BIT, (0, 1), (0, 1)):
    REPL["%s_h%d_e%d" % (bit, helper, end)] = [(OLD, fn(bit, helper, end))]

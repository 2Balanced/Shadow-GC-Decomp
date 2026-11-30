# Wave 43: RwFreeListAlloc (fn_8047FDB0): with the first entry's address as block + (heap size +
# link + alignment - 1), the heap bytes and the entry index derived from the byte counter (indexed,
# so that the counter stays live as in retail), and the search's declaration orders.
import itertools, os
SCORE = ["fn_8047FDB0"]
BS = chr(92)
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
MAC_OLD = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + sizeof(R5Link) + (alignment) - 1) & ~((alignment) - 1))"
MAC_NEW = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + ((heapSize) + sizeof(R5Link) + (alignment) - 1)) & ~((alignment) - 1))"
HEAD = "void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {"
_a = _src.index(HEAD)
_b = _src.index("    if (entry == 0) {\n        u8 *heap;", _a)
OLD = _src[_a:_b]
SEARCHES = {
 # the bytes indexed, the entry index as i * 8
 "s1": """        for (i = 0; i < heapSize; i++) {
            u8 bits = heap[i];

            if (bits != 0xFF) {
                u32 bit;

                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    u8 mask = 0x80 >> bit;

                    if (!(bits & mask)) {
                        heap[i] = mask | bits;
                        entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +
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
""",
 # pointer and index walked, the counter kept
 "s2": """        for (i = 0; i < heapSize; i++) {
            u8 bits = *heap;

            if (bits != 0xFF) {
                u32 bit;

                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    u8 mask = 0x80 >> bit;

                    if (!(bits & mask)) {
                        *heap = mask | bits;
                        entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +
                                         freeList->entrySize * (index + bit));
                        break;
                    }
                }
            } else {
                left -= 8;
            }
            if (entry != 0) {
                break;
            }
            index += 8;
            heap++;
        }
""",
 # the bytes indexed, the entry index walked
 "s3": """        for (i = 0; i < heapSize; i++, index += 8) {
            u8 bits = heap[i];

            if (bits != 0xFF) {
                u32 bit;

                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    u8 mask = 0x80 >> bit;

                    if (!(bits & mask)) {
                        heap[i] = mask | bits;
                        entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +
                                         freeList->entrySize * (index + bit));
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
""",
 # the bytes indexed, entry index as (i << 3)
 "s4": """        for (i = 0; i < heapSize; i++) {
            u8 bits = heap[i];

            if (bits != 0xFF) {
                u32 bit;

                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    u8 mask = 0x80 >> bit;

                    if (!(bits & mask)) {
                        heap[i] = mask | bits;
                        entry = (void *)(BLOCKENTRIES(block, heapSize, freeList->alignment) +
                                         freeList->entrySize * ((i << 3) + bit));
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
""",
}
DECL = {"h": "        u8 *heap = (u8 *)(block + 1);\n", "l": "        u32 left = freeList->entriesPerBlock;\n",
        "x": "        u32 index = 0;\n", "i": "        u32 i;\n"}
REPL = {}
for sk, s in SEARCHES.items():
    keys = "hlxi" if sk in ("s2", "s3") else "hli"
    for perm in itertools.permutations(keys):
        body = HEAD + """
    u32 heapSize = freeList->heapSize;
    R5Link *block = freeList->blockList.next;
    void *entry = 0;

    while (block != &freeList->blockList && entry == 0) {
""" + "".join(DECL[k] for k in perm) + "\n" + s + """        block = block->next;
    }
"""
        REPL["%s_%s" % (sk, "".join(perm))] = [(MAC_OLD, MAC_NEW), (OLD, body)]
# the first entry as block + heap size + alignment + link - 1
MAC_F = "#define BLOCKENTRIES(block, heapSize, alignment) " + BS + "\n    (((u32)(block) + (heapSize) + (alignment) + sizeof(R5Link) - 1) & ~((alignment) - 1))"
for k in list(REPL):
    REPL["f_" + k] = [(MAC_OLD, MAC_F), REPL[k][1]]

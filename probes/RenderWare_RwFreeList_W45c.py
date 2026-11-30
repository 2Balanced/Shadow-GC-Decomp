"""Wave 45 (w2): fn_804800DC (RwFreeListForAllUsed) with every local at function scope, for
build/t/climb.py over the declaration orders."""
import os
SCORE = ["fn_804800DC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("R5FreeList *fn_804800DC(R5FreeList *freeList, R5FreeListCallBack callBack, void *data) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
D = {"h": "    u32 heapSize;\n", "k": "    R5Link *block;\n", "p": "    u8 *heap;\n", "c": "    u8 *copy;\n",
     "n": "    R5Link *next;\n", "x": "    u32 index;\n", "i": "    u32 i;\n", "b": "    u8 bits;\n",
     "m": "    u32 n;\n", "t": "    u32 bit;\n", "f": "    u32 first;\n", "e": "    R5Link *end;\n"}
BODY = """    heapSize = freeList->heapSize;
    block = freeList->blockList.next;
    ENDINIT
    while (block != ENDV) {
        heap = (u8 *)(block + 1);
        copy = (u8 *)RWSRCGLOBAL(rwmalloc)(heapSize, 0x10000);
        if (copy == 0) {
            return 0;
        }
        memcpy(copy, heap, heapSize);
        next = block->next;
        heap = copy;
        index = 0;
        for (i = 0; i < heapSize; i++, heap++, index += 8) {
            bits = *heap;
            if (bits != 0) {
                n = index;
                for (bit = 0; bit < 8; bit++, n++) {
                    if (bits & (u8)(0x80 >> bit)) {
                        first = FIRST;
                        callBack((void *)(first + freeList->entrySize * n), data);
                    }
                }
            }
        }
        RWSRCGLOBAL(rwfree)(copy);
        block = next;
    }
    return freeList;
}
"""
FIRSTS = {"0": "((u32)block + (heapSize + sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1)",
          "1": "(((u32)block + heapSize) + (freeList->alignment + 7)) & ~(freeList->alignment - 1)"}
ENDV = 0
FIRST = os.environ.get("W45_FIRST", "0")
def make(order):
    b = BODY.replace("FIRST", FIRSTS[FIRST])
    if "e" in order:
        b = b.replace("ENDINIT", "end = &freeList->blockList;").replace("ENDV", "end")
    else:
        b = b.replace("    ENDINIT\n", "").replace("ENDV", "&freeList->blockList")
    fn = "R5FreeList *fn_804800DC(R5FreeList *freeList, R5FreeListCallBack callBack, void *data) {\n" + "".join(D[c] for c in order) + "\n" + b
    return _src.replace(OLD, fn, 1)
START = ["hkpcnxibmtf", "hkecnpxibmtf", "ibmtfhkpcnx"]

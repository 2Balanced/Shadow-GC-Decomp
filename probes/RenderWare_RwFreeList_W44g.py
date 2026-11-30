# Wave 44: the walk over the used entries (fn_804800DC): the block's entry base (block + heapSize,
# retail's r28) and the list's end in variables, every local at function scope in sampled
# declaration orders. Run with build/t/rs.py, then build/t/climb.py.
import os, random
SCORE = ["fn_804800DC"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("R5FreeList *fn_804800DC(R5FreeList *freeList, R5FreeListCallBack callBack, void *data) {")
_b = _src.index("\n}\n", _a) + 3
FN = _src[_a:_b]
HEAD = "R5FreeList *fn_804800DC(R5FreeList *freeList, R5FreeListCallBack callBack, void *data) {\n"
OLD = FN[len(HEAD):]
DECLS = ["u32 heapSize;", "R5Link *block;", "R5Link *end;", "u8 *heap;", "u8 *copy;", "R5Link *next;", "u32 index;", "u32 i;", "u32 base;", "u32 n;", "u32 bit;", "u8 bits;"]
def body(endloop, baseform, firstform):
    base = {"a": "        base = (u32)block + heapSize;\n", "b": "        base = (u32)block;\n        base += heapSize;\n"}[baseform]
    first = {"a": "(base + (freeList->alignment + sizeof(R5Link) - 1)) & ~(freeList->alignment - 1)",
             "b": "(base + freeList->alignment + sizeof(R5Link) - 1) & ~(freeList->alignment - 1)",
             "c": "(base + (sizeof(R5Link) + freeList->alignment - 1)) & ~(freeList->alignment - 1)"}[firstform]
    return """    heapSize = freeList->heapSize;
    block = freeList->blockList.next;
    end = &freeList->blockList;
    while (block != end) {
        heap = (u8 *)(block + 1);
        copy = (u8 *)RWSRCGLOBAL(rwmalloc)(heapSize, 0x10000);
        if (copy == 0) {
            return 0;
        }
        memcpy(copy, heap, heapSize);
        next = block->next;
        heap = copy;
""" + base + """        index = 0;
        for (i = 0; i < heapSize; i++, heap++, index += 8) {
            bits = *heap;
            if (bits != 0) {
                n = index;
                for (bit = 0; bit < 8; bit++, n++) {
                    if (bits & (u8)(0x80 >> bit)) {
                        u32 first = """ + first + """;

                        callBack((void *)(first + freeList->entrySize * n), data);
                    }
                }
            }
        }
        RWSRCGLOBAL(rwfree)(copy);
        block = next;
""" + ("        end = &freeList->blockList;\n" if endloop else "") + """    }
    return freeList;
}
"""
PAIRS = lambda decl, b: [(OLD, decl + "\n" + b)]
def GEN():
    rng = random.Random(4410)
    seen = set()
    while len(seen) < 5000:
        d = list(DECLS); rng.shuffle(d)
        decl = "".join("    " + x + "\n" for x in d)
        k = decl + "\n" + body(rng.choice([0, 1]), rng.choice("ab"), rng.choice("abc"))
        if k in seen: continue
        seen.add(k)
        dd, bb = k.split("\n\n", 1)
        yield k, PAIRS(dd + "\n", bb)

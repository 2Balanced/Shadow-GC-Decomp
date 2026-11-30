# Wave 44: RwFreeListFree (fn_8047FF50): W44b's b_h0_e1 (32 rows of volatile registers): where the
# end, the first entry and the count's variables are declared, and how the count starts.
import os, itertools
SCORE = ["fn_8047FF50"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "RenderWare", "RwFreeList.c"), encoding="utf-8").read()
_a = _src.index("R5FreeList *fn_8047FF50(R5FreeList *freeList, void *entry) {")
_b = _src.index("\n}\n", _a) + 3
OLD = _src[_a:_b]
def fn(top, firstpos, cntdecl, cntinit, hs):
    D = {"h": "    u32 heapSize = freeList->heapSize;\n" if hs == "init" else "    u32 heapSize;\n", "b": "    R5Link *block;\n", "e": "    R5Link *end;\n", "f": "    u8 *first;\n", "u": "    u32 used;\n", "i": "    u32 i;\n"}
    t = "R5FreeList *fn_8047FF50(R5FreeList *freeList, void *entry) {\n" + "".join(D[k] for k in top) + "\n"
    if hs != "init": t += "    heapSize = freeList->heapSize;\n"
    t += "    end = &freeList->blockList;\n    for (block = freeList->blockList.next; block != end; block = block->next) {\n"
    t += "        u8 *first = (u8 *)block + heapSize + sizeof(R5Link);\n\n" if "f" not in top else "        first = (u8 *)block + heapSize + sizeof(R5Link);\n"
    t += """        if ((u8 *)entry >= first && (u8 *)entry <= first + freeList->entriesPerBlock * freeList->entrySize) {
            u32 index = ((u8 *)entry - first) / freeList->entrySize;
            u8 *heap = (u8 *)(block + 1);
            u32 byte = index >> 3;
            u32 bit = index - (byte << 3);
            u8 mask = 0x80 >> bit;

            heap[byte] &= (u8)~mask;
            if (freeList->flags & 2) {
"""
    if "u" not in top: t += {"ui": "                u32 used;\n                u32 i;\n\n", "iu": "                u32 i;\n                u32 used;\n\n"}[cntdecl]
    t += {"sep": "                used = 0;\n                for (i = 0; i < heapSize; i++) {\n",
          "chain": "                for (i = used = 0; i < heapSize; i++) {\n",
          "copy": "                used = 0;\n                for (i = used; i < heapSize; i++) {\n",
          "icopy": "                i = 0;\n                used = i;\n                for (; i < heapSize; i++) {\n"}[cntinit]
    t += """                    used += heap[i];
                }
                if (used == 0) {
                    block->prev->next = block->next;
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
    return t
REPL = {}
for top in ("hbe", "ehb", "heb", "hbef", "hfbe", "fhbe", "ehbf", "hbeui", "hbeiu", "uihbe", "hbefui", "fuihbe", "efhbui"):
    for cd in ("ui", "iu"):
        for ci in ("sep", "chain", "copy", "icopy"):
            for hs in ("init", "asg"):
                REPL["%s_%s_%s_%s" % (top, cd, ci, hs)] = [(OLD, fn(top, None, cd, ci, hs))]

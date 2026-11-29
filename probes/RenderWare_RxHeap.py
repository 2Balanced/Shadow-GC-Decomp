# Wave 42 tables, built from the unit's source as it stood when each round ran; once a winning
# shape was adopted the anchors of the earlier rounds may be gone, and those variants then
# compile the current source unchanged.
# RxHeapFree (fn_8049EA2C): retail keeps the free entry in r31, the header in r30, the heap in
# r29 and the used count in r28; the flags of the two neighbours in r3 (previous) and r4 (next).
SYMBOLS = {"fn_8049EA2C": "void fn_8049EA2C(RxHeap *heap, void *block) {"}

TAIL_SAME = r"""
    if (prevFree) {
        if (nextFree) {
            RxHeapFreeEntry *e = hdr->next->freeEntry;
            if (&heap->freeBlocks[heap->entriesUsed - 1] != e) {
                *e = heap->freeBlocks[heap->entriesUsed - 1];
                e->ptr->freeEntry = e;
            }
            heap->entriesUsed--;
            hdr->prev->size += hdr->size + hdr->next->size + 2 * sizeof(RxHeapBlockHeader);
            hdr->prev->freeEntry->size = hdr->prev->size;
            hdr->prev->next = hdr->next->next;
            if (hdr->next->next != NULL) hdr->next->next->prev = hdr->prev;
        } else {
            hdr->prev->size += hdr->size + sizeof(RxHeapBlockHeader);
            hdr->prev->freeEntry->size = hdr->prev->size;
            hdr->prev->next = hdr->next;
            if (hdr->next != NULL) hdr->next->prev = hdr->prev;
        }
    } else if (nextFree) {
        hdr->size += hdr->next->size + sizeof(RxHeapBlockHeader);
        hdr->freeEntry = hdr->next->freeEntry;
        hdr->next->freeEntry->ptr = hdr;
        hdr->next->freeEntry->size = hdr->size;
        hdr->next = hdr->next->next;
        if (hdr->next != NULL) hdr->next->prev = hdr;
    } else {
        entry = HeapFreeEntryAlloc(heap);
        if (entry != NULL) {
            entry->ptr = hdr;
            entry->size = hdr->size;
            hdr->freeEntry = entry;
        }
    }
"""

BODIES = {"fn_8049EA2C": {
    "entryTop": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "entryTopNextFirst": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 nextFree;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "entryTopAssign": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr;
    s32 prevFree;
    s32 nextFree;
    hdr = (RxHeapBlockHeader *)block - 1;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "entryTopZero": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = 0;
    s32 nextFree = 0;
    if (hdr->prev != NULL && hdr->prev->freeEntry != NULL) prevFree = 1;
    if (hdr->next != NULL && hdr->next->freeEntry != NULL) nextFree = 1;
""" + TAIL_SAME,
    "entryAfterHdr": r"""
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapFreeEntry *entry;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
}}

ALLOC_BODY = r"""
        if (heap->entriesAlloced <= used) {
            u32 alloced = heap->entriesAlloced + 32;
            heap->entriesAlloced = alloced;
            entries = (RxHeapFreeEntry *)RwEngineInstance->memRealloc(
                entries, alloced * sizeof(RxHeapFreeEntry), 0x1030409);
            if (entries == NULL) {
                RWERROR(1, (0x80000013, heap->entriesAlloced * sizeof(RxHeapFreeEntry)));
                heap->entriesAlloced -= 32;
            } else {
                if (entries != heap->freeBlocks && used != 0) {
                    RxHeapFreeEntry *it = entries;
                    do {
                        it->ptr->freeEntry = it;
                        it++;
                    } while (--used != 0);
                }
                heap->freeBlocks = entries;
            }
        }
        if (entries != NULL) {
            entries += heap->entriesUsed++;
        }
        if (entries != NULL) {
            entries->ptr = hdr;
            entries->size = hdr->size;
            hdr->freeEntry = entries;
        }
"""

TAIL2 = TAIL_SAME.split("    } else {\n        entry = HeapFreeEntryAlloc")[0]

BODIES["fn_8049EA2C"].update({
    "macroUsedInner": r"""
    RxHeapFreeEntry *entries;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL2 + r"""    } else {
        u32 used = heap->entriesUsed;
        entries = heap->freeBlocks;
""" + ALLOC_BODY + "    }\n",
    "macroUsedTop": r"""
    RxHeapFreeEntry *entries;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
    u32 used;
""" + TAIL2 + r"""    } else {
        used = heap->entriesUsed;
        entries = heap->freeBlocks;
""" + ALLOC_BODY + "    }\n",
    "macroAllInner": r"""
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL2 + r"""    } else {
        u32 used = heap->entriesUsed;
        RxHeapFreeEntry *entries = heap->freeBlocks;
""" + ALLOC_BODY + "    }\n",
    "macroAllInnerEFirst": r"""
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL2 + r"""    } else {
        RxHeapFreeEntry *entries = heap->freeBlocks;
        u32 used = heap->entriesUsed;
""" + ALLOC_BODY + "    }\n",
})

BODIES["fn_8049EA2C"].update({
    "entryInitNull": r"""
    RxHeapFreeEntry *entry = NULL;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "flagsFirst": r"""
    s32 prevFree;
    s32 nextFree;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapFreeEntry *entry;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "hdrLast": r"""
    RxHeapFreeEntry *entry;
    s32 prevFree;
    s32 nextFree;
    RxHeapBlockHeader *hdr;
    hdr = (RxHeapBlockHeader *)block - 1;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "hdrFromBlockVar": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block;
    s32 prevFree;
    s32 nextFree;
    hdr--;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
})

BODIES["fn_8049EA2C"].update({
    "paramReassign": r"""
#define hdr ((RxHeapBlockHeader *)block)
    RxHeapFreeEntry *entry;
    s32 prevFree;
    s32 nextFree;
    block = (RxHeapBlockHeader *)block - 1;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME + "#undef hdr\n",
    "hdrCopyThenDec": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr;
    s32 prevFree;
    s32 nextFree;
    hdr = (RxHeapBlockHeader *)block;
    hdr = hdr - 1;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "hdrByteSub": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)((u8 *)block - sizeof(RxHeapBlockHeader));
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
})

XTRA = {"fn_8049EA2C": r"""
static inline RxHeapBlockHeader *HeapBlockHeader(void *block) {
    return (RxHeapBlockHeader *)block - 1;
}

static inline s32 HeapBlockFree(RxHeapBlockHeader *hdr) {
    return hdr != NULL && hdr->freeEntry != NULL;
}

"""}

BODIES["fn_8049EA2C"].update({
    "hdrInline": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = HeapBlockHeader(block);
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME,
    "hdrInlineNoLocal": r"""
    RxHeapFreeEntry *entry;
    s32 prevFree;
    s32 nextFree;
#define hdr HeapBlockHeader(block)
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME + "#undef hdr\n",
    "flagsInline": r"""
    RxHeapFreeEntry *entry;
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = HeapBlockFree(hdr->prev);
    s32 nextFree = HeapBlockFree(hdr->next);
""" + TAIL_SAME,
    "macroNoLocal": r"""
    RxHeapFreeEntry *entry;
    s32 prevFree;
    s32 nextFree;
#define hdr ((RxHeapBlockHeader *)block - 1)
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME + "#undef hdr\n",
})

# round 2 (wave 42): every local declared without an initializer, in retail's register order
XTRA = {}
def _rx(order, inline_alloc=False):
    D = {"entries": "    RxHeapFreeEntry *entries;\n", "hdr": "    RxHeapBlockHeader *hdr;\n",
         "prev": "    s32 prevFree;\n", "next": "    s32 nextFree;\n", "used": "    u32 used;\n"}
    body = "".join(D[x] for x in order) + r"""
    hdr = (RxHeapBlockHeader *)block - 1;
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL2 + r"""    } else {
        used = heap->entriesUsed;
        entries = heap->freeBlocks;
""" + ALLOC_BODY + "    }\n"
    return body
BODIES["fn_8049EA2C"].update({
    "r2_ehu": _rx(("entries", "hdr", "prev", "next", "used")),
    "r2_ehpnu": _rx(("entries", "hdr", "used", "prev", "next")),
    "r2_euh": _rx(("entries", "used", "hdr", "prev", "next")),
    "r2_pneh": _rx(("prev", "next", "entries", "hdr", "used")),
})

def _rx2(order, hdrexpr):
    D = {"entries": "    RxHeapFreeEntry *entries;\n", "prev": "    s32 prevFree;\n", "next": "    s32 nextFree;\n",
         "used": "    u32 used;\n"}
    body = "".join(D[x] for x in order) + "#define hdr (" + hdrexpr + ")\n" + r"""
    prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL2 + r"""    } else {
        used = heap->entriesUsed;
        entries = heap->freeBlocks;
""" + ALLOC_BODY + "    }\n#undef hdr\n"
    return body
BODIES["fn_8049EA2C"].update({
    "r3_macro_e": _rx2(("entries", "prev", "next", "used"), "(RxHeapBlockHeader *)block - 1"),
    "r3_macro_u": _rx2(("used", "entries", "prev", "next"), "(RxHeapBlockHeader *)block - 1"),
    "r3_macro_b": _rx2(("entries", "prev", "next", "used"), "(RxHeapBlockHeader *)((u8 *)block - sizeof(RxHeapBlockHeader))"),
})

# round 4: the body as a helper expanded inline (the lever of RxKeySort.c's insertion sort)
_BODY_H = r"""
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
""" + TAIL_SAME.replace("        entry = HeapFreeEntryAlloc(heap);\n        if (entry != NULL) {", "        RxHeapFreeEntry *entry = HeapFreeEntryAlloc(heap);\n        if (entry != NULL) {")
XTRA = {"fn_8049EA2C": r"""
static inline void HeapBlockFreeA(RxHeap *heap, RxHeapBlockHeader *hdr) {""" + _BODY_H + r"""}

static inline void HeapBlockFreeB(RxHeapBlockHeader *hdr, RxHeap *heap) {""" + _BODY_H + r"""}

"""}
BODIES["fn_8049EA2C"].update({
    "r4_A": "\n    HeapBlockFreeA(heap, (RxHeapBlockHeader *)block - 1);\n",
    "r4_B": "\n    HeapBlockFreeB((RxHeapBlockHeader *)block - 1, heap);\n",
    "r4_A2": "\n    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;\n    HeapBlockFreeA(heap, hdr);\n",
})

# round 5: the free-entry part as a helper of its own (an inline function changes the order in
# which GC/2.7 colours its locals, RxKeySort.c), and const variants
XTRA = {"fn_8049EA2C": r"""
static inline void HeapBlockSetFree(RxHeap *heap, RxHeapBlockHeader *hdr) {
    RxHeapFreeEntry *entry = HeapFreeEntryAlloc(heap);
    if (entry != NULL) {
        entry->ptr = hdr;
        entry->size = hdr->size;
        hdr->freeEntry = entry;
    }
}

static inline void HeapBlockSetFree2(RxHeapBlockHeader *hdr, RxHeap *heap) {
    RxHeapFreeEntry *entry = HeapFreeEntryAlloc(heap);
    if (entry != NULL) {
        entry->ptr = hdr;
        entry->size = hdr->size;
        hdr->freeEntry = entry;
    }
}
"""}
_tail_else = """    } else {
        entry = HeapFreeEntryAlloc(heap);
        if (entry != NULL) {
            entry->ptr = hdr;
            entry->size = hdr->size;
            hdr->freeEntry = entry;
        }
    }
"""
if not (_tail_else in TAIL_SAME):
    pass
_head = r"""
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
BODIES["fn_8049EA2C"].update({
    "r5_set": _head + TAIL_SAME.replace(_tail_else, "    } else {\n        HeapBlockSetFree(heap, hdr);\n    }\n"),
    "r5_set2": _head + TAIL_SAME.replace(_tail_else, "    } else {\n        HeapBlockSetFree2(hdr, heap);\n    }\n"),
})

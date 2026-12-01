/* RenderWare free lists (RwFreeList*) and the memory functions, 0x8047FA28..0x8048053C: create,
 * preallocate, destroy, allocate and free entries, the iteration over used entries, the default
 * memory functions, the memory module's open and close (the free list of free lists and the list of
 * all free lists) and RwOsGetMemoryInterface.
 *
 * One source file: its .sdata is the switch that lets free lists preallocate (0x805EDEA0), its
 * .sbss the free list module's state (0x805F1568..0x805F1578: whether it is open, the free list of
 * free lists and the list of all of them, which the create function and the memory open both use)
 * and its .bss the free list of free lists itself (0x805E2A80). Retail inlines the block release
 * (fn_8047FC24) into RwFreeListDestroy and that into the memory close.
 *
 * A block is an R5Link, a bitmap of heapSize bytes (bit 7 of byte 0 is entry 0) and the entries,
 * aligned to the free list's alignment.
 *
 * Wave 44 (probes/RenderWare_RwFreeList_W44*.py): the block release (fn_8047FC24) and
 * RwFreeListDestroy match with the list's terminator in a variable that the loop writes again
 * after each block (retail forms the address in r0 at every test; with `!= &list` in the
 * condition GC/2.7 hoists it into a saved register); RwFreeListFree (fn_8047FF50) matches with
 * the terminator in a variable, the bit's byte and position formed separately
 * (index - (byte << 3)), the bitmap's sum in an inline helper and strength reduction off.
 * Wave 45 (probes/RenderWare_RwFreeList_W45*.py): the memory close (fn_8048038C) matches with the
 * same terminator variable: what earlier waves read as a dead `li r0,0` ahead of its first load
 * is the list's address (`addi r0,0,list@sda21`, shown as `li r0,0`), formed for the first test.
 * RwFreeListAlloc (fn_8047FDB0, 39 rows to 7) has every local at function scope, the bitmap
 * scan's variables declared ahead of the block, end and count (a hill climb over the orders:
 * retail colours the scan's values first, so they take the volatile registers and the block, the
 * end and the count the saved ones), the end in a variable, the bit's index as `(i << 3) + bit`
 * and the new block's first entry returned directly. Left: retail adds `alignment + 7` to the
 * hoisted `block + heapSize` where GC/2.7 reassociates the constant outwards (about 60 spellings,
 * casts and helpers tried), and its new-block path forms the entry in r0 and copies it to r3.
 * RwFreeListForAllUsed (fn_804800DC, 29 rows to 21) has the same function-scope declarations in
 * the order the climb found, and the same reassociation left.
 * Wave 47 (r1, probes/RenderWare_RwFreeList_W47.py and declaration climbs): the reassociation is
 * copy propagation's: under `#pragma opt_propagation off` the first entry keeps retail's
 * `(block + heapSize) + (alignment + 7)` once `block + heapSize` is a variable set at the top of
 * the block walk and `alignment + 7` one of its own. fn_804800DC matches with that, the walk over
 * the copied bitmap indexed by the counter (the cursor is GC/2.7's own, coloured last, as retail
 * has it), the list's end in a variable, the index step ahead of the counter step, and the heap
 * size read through a copy (`bytes = freeList->heapSize; heapSize = bytes;`): the copy is
 * coalesced away after colouring and the block is then scheduled again, which puts both loads
 * ahead of the parameter copies as retail has them. fn_8047FDB0 is down to 1 row with the same
 * lever plus the bit index's byte base as a counter of its own, the mask written in place (no
 * variable) and the new block's first entry through a `u32` local copied to the `void *` result
 * (retail's `andc r0` / `mr r3,r0`). Left: the first entry's sum takes the `alignment + 7`
 * value's register in place, so GC/2.7 writes `add r7,r7,r9` for retail's `add r7,r9,r7` (as a
 * separate value it takes r6; in place, every spelling puts the destination operand first).
 * Wave 49 (r1, probes/RenderWare_RwFreeList_W49.py): fn_8047FDB0 matches, and the unit links.
 * The sum written as pointer arithmetic, `a7 = (u32)((u8 *)base + a7)`, keeps the block's end as
 * the first operand (retail's `add r7,r9,r7`; every integer spelling put the destination first),
 * and `#pragma opt_lifetimes off` makes `a7` one node over both its definitions, so the sum
 * lands back in the register of `alignment + 7` instead of a register of its own (r6). The
 * module state is declared in reverse address order: GC/2.7 lays .sbss out last-declared first.
 * Wave 44: retail keeps the block search's block
 * and end in the saved registers r28 and r29 that the new block and its bitmap take after the
 * allocation (W44e). Wave 43
 * (probes/RenderWare_RwFreeList_W43*.py) took fn_8047FDB0 from 66 rows to 39 and fn_804800DC
 * from 30 to 29: retail keeps the bitmap's byte counter live (the bytes are indexed by it, which
 * also adds the saved register retail has), and MWCC's reassociation of the address sums
 * depends on where the constant stands (`sizeof(R5Link) + heapSize + ...` for the new block's
 * size, `block + heapSize + alignment + sizeof(R5Link) - 1` for its first entry,
 * `block + (heapSize + sizeof(R5Link) + alignment - 1)` in the walk over the used entries).
 *
 * Written from the retail code; the fn_ symbols are kept because game code calls them by address.
 * C.
 * Flags: GC/2.7 -O4,p, no stmw/lmw, automatic inlining, -lang=c, writable pooled strings
 * (cflags_rw_r5). Measured per file against the other RenderWare flag sets: GC 2.0-2.7 give the
 * same code, GC 1.3.2, -O4,s, stmw/lmw and -inline noauto match fewer functions, and the
 * read-only string sets (cflags_rw_r3/r6/c) would move strings out of .data/.sdata. */
#include "Game/rw/r5.h"

void *memset(void *dst, int c, u32 n);
void *memcpy(void *dst, const void *src, u32 n);
void *fn_803A2DC4(u32 size);                /* malloc */
void fn_803A2D54(void *mem);                /* free */
void *fn_803A2CC8(void *mem, u32 size);     /* realloc */
void *fn_803A2C40(u32 num, u32 size);       /* calloc */

/* Whether free lists may preallocate blocks. */
RwBool lbl_805EDEA0 = 1;

/* The free list module's state (declared last first: GC/2.7 lays .sbss out in reverse order). */
R5Link lbl_805F1570;         /* the list of all free lists */
R5FreeList *lbl_805F156C;    /* the free list the free lists come from */
s32 lbl_805F1568;            /* open */

/* The free list of free lists. */
R5FreeList lbl_805E2A80;

/* The first entry of a block. */
#define BLOCKENTRIES(block, heapSize, alignment) \
    (((u32)(block) + (heapSize) + (alignment) + sizeof(R5Link) - 1) & ~((alignment) - 1))

/* Lets free lists preallocate their blocks, or not. */
void fn_8047FA28(RwBool enable) {
    lbl_805EDEA0 = enable;
}

void fn_8047FC24(R5FreeList *freeList);

/* Sets a free list up (in `inPlace` when given, else in a new one) and preallocates its blocks. */
R5FreeList *fn_8047FA30(u32 entrySize, u32 entriesPerBlock, u32 alignment, u32 preallocBlocks,
                        R5FreeList *inPlace, u32 hint) {

    R5FreeList *freeList;
    u32 heapSize;
    u32 blockSize;

    if (!lbl_805EDEA0) {
        preallocBlocks = 0;
    }
    if (alignment == 0) {
        alignment = 32;
    }
    if (inPlace == 0) {
        if (lbl_805F156C != 0) {
            inPlace = (R5FreeList *)RWSRCGLOBAL(memoryAlloc)(lbl_805F156C, hint & 0xFF0000);
        } else {
            inPlace = (R5FreeList *)RWSRCGLOBAL(rwmalloc)(sizeof(R5FreeList), hint & 0xFF0000);
        }
        if (inPlace == 0) {
            return 0;
        }
        inPlace->flags = 2;
    } else {
        inPlace->flags = 3;
    }
    freeList = inPlace;
    {
        u32 size = (entrySize + (alignment - 1)) & ~(alignment - 1);

        heapSize = (entriesPerBlock + 7) >> 3;
        freeList->entrySize = size;
        freeList->entriesPerBlock = entriesPerBlock;
        freeList->alignment = alignment;
        freeList->heapSize = heapSize;
        freeList->blockList.next = &freeList->blockList;
        freeList->blockList.prev = &freeList->blockList;
        blockSize = sizeof(R5Link) + heapSize + entriesPerBlock * size + alignment - 1;
    }
    while (preallocBlocks != 0) {
        R5Link *block = (R5Link *)RWSRCGLOBAL(rwmalloc)(blockSize, hint);

        if (block == 0) {
            fn_8047FC24(freeList);
            return 0;
        }
        block->prev = 0;
        block->next = 0;
        block->next = freeList->blockList.next;
        block->prev = &freeList->blockList;
        freeList->blockList.next->prev = block;
        freeList->blockList.next = block;
        memset(block + 1, 0, heapSize);
        preallocBlocks--;
    }
    freeList->link.next = lbl_805F1570.next;
    freeList->link.prev = &lbl_805F1570;
    lbl_805F1570.next->prev = &freeList->link;
    lbl_805F1570.next = &freeList->link;
    return freeList;
}


/* RwFreeListCreate. */
R5FreeList *fn_8047FBD8(u32 entrySize, u32 entriesPerBlock, u32 alignment, u32 hint) {
    return fn_8047FA30(entrySize, entriesPerBlock, alignment, 1, 0, hint);
}

/* RwFreeListCreateAndPreallocateSpace. */
R5FreeList *fn_8047FC04(u32 entrySize, u32 entriesPerBlock, u32 alignment, u32 preallocBlocks,
                        R5FreeList *inPlace, u32 hint) {
    return fn_8047FA30(entrySize, entriesPerBlock, alignment, preallocBlocks, inPlace, hint);
}

/* Frees a free list's blocks and the list itself. */
void fn_8047FC24(R5FreeList *freeList) {
    R5Link *block;
    R5Link *end;

    end = &freeList->blockList;
    block = freeList->blockList.next;
    while (block != end) {
        block->prev->next = block->next;
        block->next->prev = block->prev;
        RWSRCGLOBAL(rwfree)(block);
        block = freeList->blockList.next;
        end = &freeList->blockList;
    }
    if (!(freeList->flags & 1)) {
        if (lbl_805F156C == freeList || lbl_805F156C == 0) {
            RWSRCGLOBAL(rwfree)(freeList);
        } else {
            RWSRCGLOBAL(memoryFree)(lbl_805F156C, freeList);
        }
    }
}

/* RwFreeListDestroy. */
RwBool fn_8047FCDC(R5FreeList *freeList) {
    freeList->link.prev->next = freeList->link.next;
    freeList->link.next->prev = freeList->link.prev;
    fn_8047FC24(freeList);
    return 1;
}

#pragma opt_propagation off
#pragma opt_lifetimes off
/* RwFreeListAlloc: the first free entry of the blocks, else the first of a new block. */
void *fn_8047FDB0(R5FreeList *freeList, u32 hint) {
    u32 idx;
    u32 a7;
    u32 base;
    u8 bits;
    u32 i;
    u8 *heap;
    u32 bit;
    void *entry;
    R5Link *block;
    u32 heapSize;
    R5Link *end;
    u32 left;

    heapSize = freeList->heapSize;
    block = freeList->blockList.next;
    entry = 0;
    end = &freeList->blockList;
    while (block != end && entry == 0) {
        base = (u32)block + heapSize;
        heap = (u8 *)(block + 1);
        left = freeList->entriesPerBlock;
        for (i = 0, idx = 0; i < heapSize; idx += 8, i++) {
            bits = heap[i];
            if (bits != 0xFF) {
                for (bit = 0; bit < 8 && left != 0; bit++, left--) {
                    if (!(bits & (u8)(0x80 >> bit))) {
                        heap[i] = (u8)(0x80 >> bit) | bits;
                        {
                            a7 = freeList->alignment + 7;
                            a7 = (u32)((u8 *)base + a7);
                            entry = (void *)((a7 & ~(freeList->alignment - 1)) +
                                             freeList->entrySize * (idx + bit));
                        }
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
    if (entry == 0) {
        block = (R5Link *)RWSRCGLOBAL(rwmalloc)(
            sizeof(R5Link) + heapSize + freeList->entriesPerBlock * freeList->entrySize + freeList->alignment - 1,
            hint);
        if (block == 0) {
            return 0;
        }
        heap = (u8 *)(block + 1);
        memset(heap, 0, heapSize);
        block->next = freeList->blockList.next;
        block->prev = &freeList->blockList;
        freeList->blockList.next->prev = block;
        freeList->blockList.next = block;
        *heap = 0x80;
        {
            u32 first = BLOCKENTRIES(block, heapSize, freeList->alignment);
            entry = (void *)first;
        }
    }
    return entry;
}

#pragma opt_propagation reset
#pragma opt_lifetimes reset
/* RwFreeListFree: clears the entry's bit; a block left empty is freed when the list says so. */
#pragma opt_strength_reduction off
/* The sum of a block's bitmap bytes (zero: no entry in use). An inline helper: retail copies the
 * sum's zero into the index with an `mr`, which GC/2.7 does for an inlined loop only, and indexes
 * the bytes by the counter (strength reduction off). */
static inline u32 BlockUsedBytes(const u8 *heap, u32 heapSize) {
    u32 i;
    u32 used = 0;

    for (i = 0; i < heapSize; i++) {
        used += heap[i];
    }
    return used;
}

R5FreeList *fn_8047FF50(R5FreeList *freeList, void *entry) {
    u8 *first;
    u32 heapSize = freeList->heapSize;
    R5Link *block;
    R5Link *end;

    end = &freeList->blockList;
    for (block = freeList->blockList.next; block != end; block = block->next) {
        first = (u8 *)block + heapSize + sizeof(R5Link);
        if ((u8 *)entry >= first && (u8 *)entry <= first + freeList->entriesPerBlock * freeList->entrySize) {
            u32 index = ((u8 *)entry - first) / freeList->entrySize;
            u8 *heap = (u8 *)(block + 1);
            u32 byte = index >> 3;
            u32 bit = index - (byte << 3);
            u8 mask = 0x80 >> bit;

            heap[byte] &= (u8)~mask;
            if (freeList->flags & 2) {
                if (BlockUsedBytes(heap, heapSize) == 0) {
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
#pragma opt_strength_reduction reset

#pragma opt_propagation off
/* RwFreeListForAllUsed: calls `callBack` for every used entry, from a copy of each block's bitmap
 * (the callback may free entries). */
R5FreeList *fn_804800DC(R5FreeList *freeList, R5FreeListCallBack callBack, void *data) {
    u32 n;
    u32 bytes;
    u32 index;
    u32 base;
    u32 heapSize;
    R5Link *end;
    R5Link *next;
    u8 *copy;
    u8 bits;
    u32 i;
    R5Link *block;
    u32 bit;
    u32 first;
    u32 a7;
    u8 *heap;

    bytes = freeList->heapSize;
    heapSize = bytes;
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
        base = (u32)block + heapSize;
        for (i = 0, index = 0; i < heapSize; index += 8, i++) {
            bits = copy[i];
            if (bits != 0) {
                n = index;
                for (bit = 0; bit < 8; bit++, n++) {
                    if (bits & (u8)(0x80 >> bit)) {
                        a7 = freeList->alignment + 7;
                        first = (base + a7) & ~(freeList->alignment - 1);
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
#pragma opt_propagation reset

/* The default memory functions (the hint is not used). */
void *fn_80480214(u32 size, u32 hint) {
    return fn_803A2DC4(size);
}

void *fn_80480234(void *mem, u32 size, u32 hint) {
    return fn_803A2CC8(mem, size);
}

void *fn_80480254(u32 num, u32 size, u32 hint) {
    return fn_803A2C40(num, size);
}

/* Opens the free list module: the list of all free lists and the free list of free lists. */
static RwBool FreeListOpen(void) {
    lbl_805F1570.next = &lbl_805F1570;
    lbl_805F1570.prev = &lbl_805F1570;
    lbl_805F1568 = 1;
    lbl_805F156C = fn_8047FA30(sizeof(R5FreeList), 16, 32, 0, &lbl_805E2A80, 0x40000);
    if (lbl_805F156C == 0) {
        lbl_805F1568 = 0;
        return 0;
    }
    lbl_805F156C->link.prev->next = lbl_805F156C->link.next;
    lbl_805F156C->link.next->prev = lbl_805F156C->link.prev;
    return 1;
}

/* Opens the memory module: the free lists, then the memory functions (the caller's, else the
 * defaults). */
RwBool fn_80480274(const R5MemoryFunctions *functions) {
    if (!FreeListOpen()) {
        return 0;
    }
    if (functions != 0) {
        *(R5MemoryFunctions *)&RWSRCGLOBAL(rwmalloc) = *functions;
    } else {
        RWSRCGLOBAL(rwmalloc) = fn_80480214;
        RWSRCGLOBAL(rwfree) = fn_803A2D54;
        RWSRCGLOBAL(rwrealloc) = fn_80480234;
        RWSRCGLOBAL(rwcalloc) = fn_80480254;
    }
    return 1;
}

/* Closes the memory module: destroys every free list, then the free list of free lists. */
void fn_8048038C(void) {
    R5Link *link;
    R5Link *end;

    end = &lbl_805F1570;
    link = lbl_805F1570.next;
    while (link != end) {
        R5FreeList *freeList = (R5FreeList *)((u8 *)link - 0x1C);

        fn_8047FCDC(freeList);
        link = lbl_805F1570.next;
        end = &lbl_805F1570;
    }
    fn_8047FCDC(lbl_805F156C);
    lbl_805F156C = 0;
    lbl_805F1568 = 0;
}

/* RwOsGetMemoryInterface: the memory functions (RwEngineInstance + 0x108). */
R5MemoryFunctions *fn_80480530(void) {
    return (R5MemoryFunctions *)&RWSRCGLOBAL(rwmalloc);
}

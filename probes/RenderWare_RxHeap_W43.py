"""Wave 43 (w5): fn_8049EA2C (RxHeapFree): the neighbours as locals, with and without CSE."""
SCORE = ["fn_8049EA2C"]
SIG = "void fn_8049EA2C(RxHeap *heap, void *block) {"
OLD_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
NEW_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    s32 prevFree = (prev != NULL && prev->freeEntry != NULL);
    RxHeapBlockHeader *next = hdr->next;
    s32 nextFree = (next != NULL && next->freeEntry != NULL);
"""
NEW_HEAD2 = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    RxHeapBlockHeader *next;
    s32 prevFree = (prev != NULL && prev->freeEntry != NULL);
    s32 nextFree;
    next = hdr->next;
    nextFree = (next != NULL && next->freeEntry != NULL);
"""
E1_OLD = "            RxHeapFreeEntry *entry = hdr->next->freeEntry;\n"
E1_NEW = "            RxHeapFreeEntry *entry = next->freeEntry;\n"
E2_OLD = "            hdr->prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E2_NEW = "            prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E3_OLD = "        hdr->size += hdr->next->size + sizeof(RxHeapBlockHeader);\n"
E3_NEW = "        hdr->size += next->size + sizeof(RxHeapBlockHeader);\n"
END = "\n}\n\n/* Lays a super block out"
REPL = {}
for cse in ("on", "off"):
    for hn, h in (("h1", NEW_HEAD), ("h2", NEW_HEAD2)):
        pairs = [(OLD_HEAD, h), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW)]
        if cse == "off":
            pairs.append((SIG, "#pragma opt_common_subs off\n" + SIG))
            pairs.append(("        }\n    }\n}\n\n/* Lays a super block out", "        }\n    }\n}\n#pragma opt_common_subs reset\n\n/* Lays a super block out"))
        REPL["%s_%s" % (hn, cse)] = pairs

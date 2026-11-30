"""Wave 43 (w5): fn_8049EA2C (RxHeapFree): int flags, with and without the CSE pragma and locals."""
SCORE = ["fn_8049EA2C"]
SIG = "void fn_8049EA2C(RxHeap *heap, void *block) {"
OLD_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
INTHEAD = OLD_HEAD.replace("s32 prevFree", "int prevFree").replace("s32 nextFree", "int nextFree")
LOCHEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    int prevFree = (prev != NULL && prev->freeEntry != NULL);
    RxHeapBlockHeader *next = hdr->next;
    int nextFree = (next != NULL && next->freeEntry != NULL);
"""
E1_OLD = "            RxHeapFreeEntry *entry = hdr->next->freeEntry;\n"
E1_NEW = "            RxHeapFreeEntry *entry = next->freeEntry;\n"
E2_OLD = "            hdr->prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E2_NEW = "            prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E3_OLD = "        hdr->size += hdr->next->size + sizeof(RxHeapBlockHeader);\n"
E3_NEW = "        hdr->size += next->size + sizeof(RxHeapBlockHeader);\n"
CSE = [(SIG, "#pragma opt_common_subs off\n" + SIG),
       ("        }\n    }\n}\n\n/* Lays a super block out", "        }\n    }\n}\n#pragma opt_common_subs reset\n\n/* Lays a super block out")]
REPL = {
    "int_only": [(OLD_HEAD, INTHEAD)],
    "int_cseoff": [(OLD_HEAD, INTHEAD)] + CSE,
    "int_loc": [(OLD_HEAD, LOCHEAD), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW)],
    "int_loc_cseoff": [(OLD_HEAD, LOCHEAD), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW)] + CSE,
}

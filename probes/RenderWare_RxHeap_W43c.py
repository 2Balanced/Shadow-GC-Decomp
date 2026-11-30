"""Wave 43 (w5): fn_8049EA2C (RxHeapFree): the neighbours loaded inside the flags' tests."""
SCORE = ["fn_8049EA2C"]
SIG = "void fn_8049EA2C(RxHeap *heap, void *block) {"
OLD_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
HEADS = {
    "x1": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev;
    RxHeapBlockHeader *next;
    s32 prevFree = ((prev = hdr->prev) != NULL && prev->freeEntry != NULL);
    s32 nextFree = ((next = hdr->next) != NULL && next->freeEntry != NULL);
""",
    "x2": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *next;
    RxHeapBlockHeader *prev;
    s32 nextFree;
    s32 prevFree;
    prevFree = ((prev = hdr->prev) != NULL && prev->freeEntry != NULL);
    nextFree = ((next = hdr->next) != NULL && next->freeEntry != NULL);
""",
    "x3": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev;
    RxHeapBlockHeader *next;
    s32 prevFree;
    s32 nextFree;
    prevFree = ((prev = hdr->prev) != NULL && prev->freeEntry != NULL);
    nextFree = ((next = hdr->next) != NULL && next->freeEntry != NULL);
""",
}
E1_OLD = "            RxHeapFreeEntry *entry = hdr->next->freeEntry;\n"
E1_NEW = "            RxHeapFreeEntry *entry = next->freeEntry;\n"
E2_OLD = "            hdr->prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E2_NEW = "            prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E3_OLD = "        hdr->size += hdr->next->size + sizeof(RxHeapBlockHeader);\n"
E3_NEW = "        hdr->size += next->size + sizeof(RxHeapBlockHeader);\n"
REPL = {}
for hn, h in HEADS.items():
    for cse in ("off", "on"):
        pairs = [(OLD_HEAD, h), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW)]
        if cse == "off":
            pairs.append((SIG, "#pragma opt_common_subs off\n" + SIG))
            pairs.append(("        }\n    }\n}\n\n/* Lays a super block out", "        }\n    }\n}\n#pragma opt_common_subs reset\n\n/* Lays a super block out"))
        REPL[hn + cse] = pairs

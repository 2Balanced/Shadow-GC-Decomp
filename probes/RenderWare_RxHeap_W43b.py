"""Wave 43 (w5): fn_8049EA2C (RxHeapFree): the two flags' registers (on top of h1_off)."""
import itertools
SCORE = ["fn_8049EA2C"]
SIG = "void fn_8049EA2C(RxHeap *heap, void *block) {"
OLD_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
HEADS = {
    "a": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    s32 prevFree = (prev != NULL && prev->freeEntry != NULL);
    RxHeapBlockHeader *next = hdr->next;
    s32 nextFree = (next != NULL && next->freeEntry != NULL);
""",
    "b": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 nextFree;
    s32 prevFree;
    RxHeapBlockHeader *prev = hdr->prev;
    RxHeapBlockHeader *next;
    prevFree = (prev != NULL && prev->freeEntry != NULL);
    next = hdr->next;
    nextFree = (next != NULL && next->freeEntry != NULL);
""",
    "c": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    RxHeapBlockHeader *next;
    s32 prevFree = 0;
    s32 nextFree = 0;
    if (prev != NULL && prev->freeEntry != NULL) prevFree = 1;
    next = hdr->next;
    if (next != NULL && next->freeEntry != NULL) nextFree = 1;
""",
    "d": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    RxHeapBlockHeader *next;
    s32 nextFree = 0;
    s32 prevFree = 0;
    if (prev != NULL && prev->freeEntry != NULL) prevFree = 1;
    next = hdr->next;
    if (next != NULL && next->freeEntry != NULL) nextFree = 1;
""",
    "e": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *next;
    RxHeapBlockHeader *prev = hdr->prev;
    RwBool prevFree = (prev != NULL && prev->freeEntry != NULL);
    RwBool nextFree;
    next = hdr->next;
    nextFree = (next != NULL && next->freeEntry != NULL);
""",
    "f": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *prev = hdr->prev;
    RxHeapBlockHeader *next = hdr->next;
    s32 prevFree = (prev != NULL && prev->freeEntry != NULL);
    s32 nextFree = (next != NULL && next->freeEntry != NULL);
""",
    "g": """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    RxHeapBlockHeader *next = hdr->next;
    RxHeapBlockHeader *prev = hdr->prev;
    s32 prevFree = (prev != NULL && prev->freeEntry != NULL);
    s32 nextFree = (next != NULL && next->freeEntry != NULL);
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
    for lt in ("", "lt"):
        pairs = [(OLD_HEAD, h), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW)]
        pre = "#pragma opt_common_subs off\n" + ("#pragma opt_lifetimes off\n" if lt else "")
        post = ("#pragma opt_lifetimes reset\n" if lt else "") + "#pragma opt_common_subs reset\n"
        pairs.append((SIG, pre + SIG))
        pairs.append(("        }\n    }\n}\n\n/* Lays a super block out", "        }\n    }\n}\n" + post + "\n/* Lays a super block out"))
        REPL[hn + lt] = pairs

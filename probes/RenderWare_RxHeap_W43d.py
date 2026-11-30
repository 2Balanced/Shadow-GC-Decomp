"""Wave 43 (w5): fn_8049EA2C (RxHeapFree): the flags' types and forms (CSE off, neighbours local)."""
SCORE = ["fn_8049EA2C"]
SIG = "void fn_8049EA2C(RxHeap *heap, void *block) {"
OLD_HEAD = """void fn_8049EA2C(RxHeap *heap, void *block) {
    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;
    s32 prevFree = (hdr->prev != NULL && hdr->prev->freeEntry != NULL);
    s32 nextFree = (hdr->next != NULL && hdr->next->freeEntry != NULL);
"""
def head(t1, t2, form):
    if form == "and":
        e1, e2 = "(prev != NULL && prev->freeEntry != NULL)", "(next != NULL && next->freeEntry != NULL)"
    elif form == "tern":
        e1, e2 = "(prev != NULL && prev->freeEntry != NULL) ? 1 : 0", "(next != NULL && next->freeEntry != NULL) ? 1 : 0"
    else:
        e1, e2 = "(prev && prev->freeEntry)", "(next && next->freeEntry)"
    return ("void fn_8049EA2C(RxHeap *heap, void *block) {\n"
            "    RxHeapBlockHeader *hdr = (RxHeapBlockHeader *)block - 1;\n"
            "    RxHeapBlockHeader *prev = hdr->prev;\n"
            "    %s prevFree = %s;\n"
            "    RxHeapBlockHeader *next = hdr->next;\n"
            "    %s nextFree = %s;\n") % (t1, e1, t2, e2)
E1_OLD = "            RxHeapFreeEntry *entry = hdr->next->freeEntry;\n"
E1_NEW = "            RxHeapFreeEntry *entry = next->freeEntry;\n"
E2_OLD = "            hdr->prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E2_NEW = "            prev->size += hdr->size + sizeof(RxHeapBlockHeader);\n"
E3_OLD = "        hdr->size += hdr->next->size + sizeof(RxHeapBlockHeader);\n"
E3_NEW = "        hdr->size += next->size + sizeof(RxHeapBlockHeader);\n"
REPL = {}
for t in ("s32", "u32", "u8", "s8", "s16", "int"):
    for form in ("and", "tern", "bare"):
        pairs = [(OLD_HEAD, head(t, t, form)), (E1_OLD, E1_NEW), (E2_OLD, E2_NEW), (E3_OLD, E3_NEW),
                 (SIG, "#pragma opt_common_subs off\n" + SIG),
                 ("        }\n    }\n}\n\n/* Lays a super block out", "        }\n    }\n}\n#pragma opt_common_subs reset\n\n/* Lays a super block out")]
        REPL[t + "_" + form] = pairs

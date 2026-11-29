"""Wave 42, RenderWare/RpClump: fn_80457608 (RpClumpAddAtomic)."""
SCORE = ["fn_80457608"]
OLD = """void fn_80457608(u32 *object, u32 *other) {
    u32 next = object[2];
    u32 *node = object + 2;
    u32 newNext = (u32)other + 0x40;
    other[0x10] = next;
    other[0x11] = (u32)node;
    node = (u32 *)object[2];
    node[1] = newNext;
    object[2] = newNext;
    other[0x0F] = (u32)object;
}"""
V = {
"r1": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    u32 next = clump[2];
    u32 *node = clump + 2;
    u32 newNext = (u32)atomic + 0x40;
    atomic[0x10] = next;
    atomic[0x11] = (u32)node;
    node = (u32 *)clump[2];
    node[1] = newNext;
    clump[2] = newNext;
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"r2": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    u32 *list = clump + 2;
    u32 *link = atomic + 0x10;

    link[0] = list[0];
    link[1] = (u32)list;
    ((u32 *)list[0])[1] = (u32)link;
    list[0] = (u32)link;
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"r3": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    atomic[0x10] = clump[2];
    atomic[0x11] = (u32)(clump + 2);
    ((u32 *)clump[2])[1] = (u32)(atomic + 0x10);
    clump[2] = (u32)(atomic + 0x10);
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
}
REPL = {k: [(OLD, v), ("void fn_80457608();", "u32 *fn_80457608();")] for k, v in V.items()}
LL = """typedef struct ClumpLLLink {
    struct ClumpLLLink *next;
    struct ClumpLLLink *prev;
} ClumpLLLink;

"""
V2 = {
"s1": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    ClumpLLLink *list = (ClumpLLLink *)(clump + 2);
    ClumpLLLink *link = (ClumpLLLink *)(atomic + 0x10);

    link->next = list->next;
    link->prev = list;
    list->next->prev = link;
    list->next = link;
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"s2": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    ClumpLLLink *link = (ClumpLLLink *)(atomic + 0x10);
    ClumpLLLink *list = (ClumpLLLink *)(clump + 2);

    link->next = list->next;
    link->prev = list;
    list->next->prev = link;
    list->next = link;
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"s3": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    ((ClumpLLLink *)(atomic + 0x10))->next = ((ClumpLLLink *)(clump + 2))->next;
    ((ClumpLLLink *)(atomic + 0x10))->prev = (ClumpLLLink *)(clump + 2);
    ((ClumpLLLink *)(clump + 2))->next->prev = (ClumpLLLink *)(atomic + 0x10);
    ((ClumpLLLink *)(clump + 2))->next = (ClumpLLLink *)(atomic + 0x10);
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"s4": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    ClumpLLLink *link = (ClumpLLLink *)(atomic + 0x10);

    link->next = ((ClumpLLLink *)(clump + 2))->next;
    link->prev = (ClumpLLLink *)(clump + 2);
    ((ClumpLLLink *)(clump + 2))->next->prev = link;
    ((ClumpLLLink *)(clump + 2))->next = link;
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
"s5": """u32 *fn_80457608(u32 *clump, u32 *atomic) {
    ClumpLLLink *list = (ClumpLLLink *)(clump + 2);

    ((ClumpLLLink *)(atomic + 0x10))->next = list->next;
    ((ClumpLLLink *)(atomic + 0x10))->prev = list;
    list->next->prev = (ClumpLLLink *)(atomic + 0x10);
    list->next = (ClumpLLLink *)(atomic + 0x10);
    atomic[0x0F] = (u32)clump;
    return clump;
}""",
}
REPL = {k: [(OLD, LL + v), ("void fn_80457608();", "u32 *fn_80457608();")] for k, v in V2.items()}

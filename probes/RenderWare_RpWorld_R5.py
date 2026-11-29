"""RenderWare/RpWorld.c round 5: the world-list walk of RpWorldDestroy (fn_8045FFA0), scored both
standalone and as retail expands it into RpWorldCreate (fn_80460138), where the sentinel and the
cursor trade r3/r5."""
W = """    RwLLLink *current;
    RwLLLink *sentinel = &RPWORLDGLOBAL(worldList).link;
    current = sentinel->next;
    while (current != sentinel) {
        rpWorldListEntry *entry = (rpWorldListEntry *)((u8 *)current - 8);
        if (entry->world == world) {
            entry->link.prev->next = entry->link.next;
            entry->link.next->prev = entry->link.prev;
            RwFreeListFree(RPWORLDGLOBAL(entryFreeList), entry);
            break;
        }
        current = current->next;
    }
"""
BODY = """        rpWorldListEntry *entry = (rpWorldListEntry *)((u8 *)current - 8);
        if (entry->world == world) {
            entry->link.prev->next = entry->link.next;
            entry->link.next->prev = entry->link.prev;
            RwFreeListFree(RPWORLDGLOBAL(entryFreeList), entry);
            break;
        }
"""
HELPER = """/* Takes a world off the module's list of worlds. */
static inline void WorldRemoveFromList(RpWorld *world) {
%s}

"""
ANCHOR = "/* RpWorldDestroy: takes the world off"
REPL = {
    "base": [],
    "for": [(W, """    RwLLLink *current;
    RwLLLink *sentinel = &RPWORLDGLOBAL(worldList).link;
    for (current = sentinel->next; current != sentinel; current = current->next) {
""" + BODY + "    }\n")],
    "cur_first": [(W, """    RwLLLink *current = RPWORLDGLOBAL(worldList).link.next;
    RwLLLink *sentinel = &RPWORLDGLOBAL(worldList).link;
    while (current != sentinel) {
""" + BODY + "        current = current->next;\n    }\n")],
    "sent_first_decl": [(W, """    RwLLLink *sentinel = &RPWORLDGLOBAL(worldList).link;
    RwLLLink *current = sentinel->next;
    while (current != sentinel) {
""" + BODY + "        current = current->next;\n    }\n")],
    "list_ptr": [(W, """    RwLinkList *list = &RPWORLDGLOBAL(worldList);
    RwLLLink *current = list->link.next;
    while (current != &list->link) {
""" + BODY + "        current = current->next;\n    }\n")],
    "helper": [(W, "    WorldRemoveFromList(world);\n"), (ANCHOR, HELPER % W + ANCHOR)],
    "helper_for": [(W, "    WorldRemoveFromList(world);\n"), (ANCHOR, HELPER % ("""    RwLLLink *current;
    RwLLLink *sentinel = &RPWORLDGLOBAL(worldList).link;
    for (current = sentinel->next; current != sentinel; current = current->next) {
""" + BODY + "    }\n") + ANCHOR)],
    "helper_list": [(W, "    WorldRemoveFromList(world);\n"), (ANCHOR, HELPER % ("""    RwLinkList *list = &RPWORLDGLOBAL(worldList);
    RwLLLink *current = list->link.next;
    while (current != &list->link) {
""" + BODY + "        current = current->next;\n    }\n") + ANCHOR)],
    "entry_world_cur": [(W, W.replace("        if (entry->world == world) {", "        if (*(RpWorld **)((u8 *)current - 8) == world) {"))],
}
SCORE = ["fn_80460138", "fn_8045FFA0"]

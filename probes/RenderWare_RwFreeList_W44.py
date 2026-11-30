# Wave 44: the block release (fn_8047FC24): retail forms the block list's address in r0 at every
# test of the loop. Loop spellings with the terminator in a variable written in the loop, a pointer
# to the list, and the loop-invariant and other pragmas.
import itertools
SCORE = ["fn_8047FC24"]
OLD = """    R5Link *block;

    for (block = freeList->blockList.next; block != &freeList->blockList; block = freeList->blockList.next) {
        block->prev->next = block->next;
        block->next->prev = block->prev;
        RWSRCGLOBAL(rwfree)(block);
    }
"""
BODY = "        block->prev->next = block->next;\n        block->next->prev = block->prev;\n        RWSRCGLOBAL(rwfree)(block);\n"
F = {
 "whileassign": "    R5Link *block;\n\n    while ((block = freeList->blockList.next) != &freeList->blockList) {\n" + BODY + "    }\n",
 "endvar": "    R5Link *block;\n    R5Link *end;\n\n    block = freeList->blockList.next;\n    end = &freeList->blockList;\n    while (block != end) {\n" + BODY + "        block = freeList->blockList.next;\n        end = &freeList->blockList;\n    }\n",
 "endvar2": "    R5Link *block;\n    R5Link *end;\n\n    end = &freeList->blockList;\n    block = freeList->blockList.next;\n    while (block != end) {\n" + BODY + "        block = freeList->blockList.next;\n        end = &freeList->blockList;\n    }\n",
 "listptr": "    R5Link *block;\n    R5Link *list = &freeList->blockList;\n\n    while ((block = list->next) != list) {\n" + BODY + "    }\n",
 "forcomma": "    R5Link *block;\n    R5Link *end;\n\n    for (block = freeList->blockList.next, end = &freeList->blockList; block != end; block = freeList->blockList.next, end = &freeList->blockList) {\n" + BODY + "    }\n",
 "volend": "    R5Link *block;\n\n    for (block = freeList->blockList.next; block != (R5Link *)((u8 *)freeList + 16); block = freeList->blockList.next) {\n" + BODY + "    }\n",
}
PR = {"none": [], "licm": ["opt_loop_invariants"], "cse": ["opt_common_subs"], "licm+cse": ["opt_loop_invariants", "opt_common_subs"], "prop": ["opt_propagation"], "licm+prop": ["opt_loop_invariants", "opt_propagation"], "life": ["opt_lifetimes"], "sr": ["opt_strength_reduction"], "licm+sr": ["opt_loop_invariants", "opt_strength_reduction"]}
HEAD = "void fn_8047FC24(R5FreeList *freeList) {\n    R5Link *block;"
REPL = {}
for fk, pk in itertools.product(list(F) + ["asis"], PR):
    rep = [] if fk == "asis" else [(OLD, F[fk])]
    if PR[pk]:
        first = (F[fk] if fk != "asis" else OLD).split("\n")[0]
        rep.append(("void fn_8047FC24(R5FreeList *freeList) {\n" + first, "".join("#pragma %s off\n" % p for p in PR[pk]) + "void fn_8047FC24(R5FreeList *freeList) {\n" + first))
    REPL[fk + "_" + pk] = rep

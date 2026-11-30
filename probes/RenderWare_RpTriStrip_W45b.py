"""Wave 45 (w1), RpTriStrip: the engine's memory and free-list functions as inline wrappers (a
value of their own per call: more interference neighbours for the long-lived parameters)."""
import itertools
SCORE = ["fn_8045CA38", "fn_8045D3A8", "fn_8045E904", "fn_8045EF64", "fn_8045D898", "fn_8045E51C", "fn_8045CED8", "fn_8045F1FC", "fn_8045EF3C"]
A = "/* The untyped drafts below still index the engine block by offset. */\n"
W = {
 "m": "#undef RwMalloc\nstatic inline void *RwMalloc(u32 size, u32 hint) {\n    return RWSRCGLOBAL(rwmalloc)(size, hint);\n}\n",
 "f": "#undef RwFree\nstatic inline void RwFree(void *block) {\n    RWSRCGLOBAL(rwfree)(block);\n}\n",
 "r": "#undef RwRealloc\nstatic inline void *RwRealloc(void *block, u32 size, u32 hint) {\n    return RWSRCGLOBAL(rwrealloc)(block, size, hint);\n}\n",
 "a": "#undef RwFreeListAlloc\nstatic inline void *RwFreeListAlloc(RwFreeList *list, u32 hint) {\n    return RWSRCGLOBAL(freeListAlloc)(list, hint);\n}\n",
 "l": "#undef RwFreeListFree\nstatic inline void RwFreeListFree(RwFreeList *list, void *block) {\n    RWSRCGLOBAL(freeListFree)(list, block);\n}\n",
}
REPL = {}
for n in (1, 2, 5):
    for c in itertools.combinations("mfral", n):
        REPL["w_" + "".join(c)] = [(A, "".join(W[x] for x in c) + A)]

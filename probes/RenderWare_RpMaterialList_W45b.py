"""Wave 45 (w1), RpMaterialList fn_8045B924: retail colours the two parameters first (r31/r30),
which needs them at 19 or more interference neighbours; the engine's memory functions and the
error report as inline functions (each result a value of its own) instead of macros."""
SCORE = ["fn_8045B924", "fn_8045B6F0", "fn_8045B7AC", "fn_8045B8EC", "fn_8045B79C", "fn_8045B788"]
A = "s32 fn_8047CF50(RwStream *, u32, u32 *, u32 *); /* RwStreamFindChunk */\n"
FREE = "#undef RwFree\nstatic inline void RwFree(void *block) {\n    RWSRCGLOBAL(rwfree)(block);\n}\n"
MALLOC = "#undef RwMalloc\nstatic inline void *RwMalloc(u32 size, u32 hint) {\n    return RWSRCGLOBAL(rwmalloc)(size, hint);\n}\n"
REALLOC = "#undef RwRealloc\nstatic inline void *RwRealloc(void *block, u32 size, u32 hint) {\n    return RWSRCGLOBAL(rwrealloc)(block, size, hint);\n}\n"
import itertools
REPL = {}
P = {"f": FREE, "m": MALLOC, "r": REALLOC}
for n in (1, 2, 3):
    for c in itertools.combinations("fmr", n):
        REPL["w_" + "".join(c)] = [(A, A + "".join(P[x] for x in c))]

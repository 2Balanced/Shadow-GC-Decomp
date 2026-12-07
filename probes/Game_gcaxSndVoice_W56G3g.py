"""Wave 56 (agent G3): fn_8043C89C: the table reference macros as inline functions (their results
are copies the allocator counts as neighbours under opt_propagation off)."""
import itertools
SCORE = ["fn_8043C89C"]
SRC = open("src/Game/gcaxSndVoice.c", encoding="utf-8").read()
NL = "\r\n" if "\r\n" in SRC else "\n"
i0 = SRC.index("void fn_8043C89C(GcaxListNode **list, int bank, u32 program, int key, int data) {")
i1 = SRC.index(NL + "}" + NL, i0) + len(NL + "}" + NL)
FN = SRC[i0:i1]
ANCH = "#pragma opt_propagation off" + NL + "void fn_8043C89C("
assert ANCH in SRC
INL = ("static inline u32 RefCount(GcaxTableRef ref) {" + NL + "    return ref >> 24;" + NL + "}" + NL +
       "static inline u32 RefOffset(GcaxTableRef ref) {" + NL + "    return ref & 0xFFFFFF;" + NL + "}" + NL +
       "static inline void *RefData(void *base, GcaxTableRef ref) {" + NL + "    return (u8 *)base + (ref & 0xFFFFFF);" + NL + "}" + NL)
USES = [
 ("GCAX_REF_COUNT(table->m_programs)", "RefCount(table->m_programs)"),
 ("GCAX_REF_OFFSET(table->m_programs)", "RefOffset(table->m_programs)"),
 ("GCAX_REF_OFFSET(table->m_first)", "RefOffset(table->m_first)"),
 ("GCAX_REF_OFFSET(layerRef)", "RefOffset(layerRef)"),
 ("GCAX_REF_COUNT(layerRef)", "RefCount(layerRef)"),
 ("GCAX_REF_OFFSET(regionRef)", "RefOffset(regionRef)"),
 ("GCAX_REF_COUNT(regionRef)", "RefCount(regionRef)"),
]
REPL = {"base": []}
for mask in range(1, 128):
    fn = FN
    for k, (a, b) in enumerate(USES):
        if mask >> k & 1:
            assert a in fn
            fn = fn.replace(a, b)
    REPL["m%03d" % mask] = [(FN, fn), (ANCH, INL + ANCH)]

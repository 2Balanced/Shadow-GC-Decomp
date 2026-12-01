"""Wave 47 (r3): fn_80444088: memcpy/memset through inline wrappers that return the call's result
(a coalesced copy, one neighbour more for the destination atomic)."""
SCORE = ["fn_80444088"]
ANCH = "/* Atomic copy callback: the weights"
H = """static inline void *R1DMorphMemCopy(void *d, const void *s, u32 n) { return memcpy(d, s, n); }
static inline void *R1DMorphMemClear(void *d, u32 n) { return memset(d, 0, n); }
static inline void *R1DMorphMemCopyL(void *d, const void *s, u32 n) { void *r = memcpy(d, s, n); return r; }
static inline void *R1DMorphMemClearL(void *d, u32 n) { void *r = memset(d, 0, n); return r; }

"""
C = "                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n"
S = "                    memset(dstData->m_values, 0, count * sizeof(float));\n"
REPL = {
 "c": [(ANCH, H + ANCH), (C, "                    R1DMorphMemCopy(dstData->m_values, srcData->m_values, count * sizeof(float));\n")],
 "s": [(ANCH, H + ANCH), (S, "                    R1DMorphMemClear(dstData->m_values, count * sizeof(float));\n")],
 "cs": [(ANCH, H + ANCH), (C, "                    R1DMorphMemCopy(dstData->m_values, srcData->m_values, count * sizeof(float));\n"), (S, "                    R1DMorphMemClear(dstData->m_values, count * sizeof(float));\n")],
 "cL": [(ANCH, H + ANCH), (C, "                    R1DMorphMemCopyL(dstData->m_values, srcData->m_values, count * sizeof(float));\n")],
 "sL": [(ANCH, H + ANCH), (S, "                    R1DMorphMemClearL(dstData->m_values, count * sizeof(float));\n")],
 "csL": [(ANCH, H + ANCH), (C, "                    R1DMorphMemCopyL(dstData->m_values, srcData->m_values, count * sizeof(float));\n"), (S, "                    R1DMorphMemClearL(dstData->m_values, count * sizeof(float));\n")],
}

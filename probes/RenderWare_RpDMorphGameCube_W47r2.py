"""Wave 47 (r2): fn_80444E7C - the atomic (r30) and the atomic data offset (r31) (alloctrace: the atomic is
pushed a pass later than the offset)."""
SCORE = ["fn_80444E7C"]
SIG = "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);\n    u32 targetFlags;\n    R1Atomic *atomic = object;\n"
REPL = {
 "A": [(SIG, "R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(atomic);\n    u32 targetFlags;\n")],
 "B": [(SIG, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n    R1Atomic *atomic = object;\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(atomic);\n    u32 targetFlags;\n")],
 "C": [(SIG, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);\n    u32 targetFlags;\n    R1Atomic *atomic = (R1Atomic *)object;\n")],
 "D": [(SIG, "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {\n    R1DMorphAtomicData *atomicData;\n    u32 targetFlags;\n    R1Atomic *atomic = object;\n"), ("    geometry = atomic->m_geometry;\n", "    atomicData = DMORPH_ATOMIC(object);\n    geometry = atomic->m_geometry;\n")],
}

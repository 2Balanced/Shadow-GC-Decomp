"""Wave 49 (r2): fn_80444E7C: the atomic data offset (retail r31) and the atomic (r30) coloured first:
the atomic data written through the macro at each use, the parameter typed."""
SCORE = ["fn_80444E7C"]
D = "    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(object);\n    R1Atomic *atomic = object;\n"
SIG = "R1Atomic *fn_80444E7C(void *object, R1ResEntry **repEntry) {"
U = "atomicData->m_values[i]"
def uses(new):
    return [(U, new)] * 8
REPL = {
 "macro_atomic": [(D, "    R1Atomic *atomic = object;\n")] + uses("DMORPH_ATOMIC(atomic)->m_values[i]"),
 "macro_object": [(D, "    R1Atomic *atomic = object;\n")] + uses("DMORPH_ATOMIC(object)->m_values[i]"),
 "param_typed": [(SIG, "R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {"), (D, "    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(atomic);\n")],
 "param_macro": [(SIG, "R1Atomic *fn_80444E7C(R1Atomic *atomic, R1ResEntry **repEntry) {"), (D, "")] + uses("DMORPH_ATOMIC(atomic)->m_values[i]"),
 "atomic_first": [(D, "    R1Atomic *atomic = object;\n    R1DMorphAtomicData *atomicData = DMORPH_ATOMIC(atomic);\n")],
}

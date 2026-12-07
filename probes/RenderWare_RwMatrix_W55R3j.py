"""Wave 55 (R3): fn_8047E990: scoped optimizer pragmas with the W55R3i copy forms."""
exec(open("probes/RenderWare_RwMatrix_W55R3i.py").read().split("REPL = {")[0])
FN = "RwMatrix *fn_8047E990(RwMatrix *matrix, const RwV3d *tolerance) {\n"
END = "    matrix->flags = flags;\n    return matrix;\n}\n"
FORMS = {
 "base": A,
 "c1": "    isIdentity = 0;\n    check = isIdentity;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n",
 "c2": "    check = isIdentity = 0;\n    if (isNormal && isOrthogonal) {\n        check = 1;\n    }\n    if (check) {\n",
}
REPL = {}
for p in ("opt_propagation", "opt_common_subs", "opt_dead_assignments", "opt_lifetimes", "opt_loop_invariants"):
    for n, f in FORMS.items():
        REPL[n + "_" + p] = [(FN, "#pragma %s off\n" % p + FN), (END, END + "#pragma %s reset\n" % p), (A, f)]

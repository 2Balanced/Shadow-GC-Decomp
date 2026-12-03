"""Wave 51 (R1): fn_80450938's two rows left (fn_8046C0D4's: (lists + listsSize) + 31 kept in
that order, the mesh offset started as a copy of the counter's zero)."""
import itertools
SCORE = ["fn_80450938"]
SIG = "R2ResEntry *fn_80450938(R2Geometry *geometry, void *owner, R2ResEntry **ownerRef) {"
END = "    fn_80394F2C();\n    return entry;\n}\n"
L = "    for (k = 0, offset = 0; k < geometry->mesh->numMeshes; k++) {\n"
LV = {
 "cur": L,
 "ok": "    for (k = 0, offset = k; k < geometry->mesh->numMeshes; k++) {\n",
 "ko": "    for (offset = 0, k = offset; k < geometry->mesh->numMeshes; k++) {\n",
 "chain": "    for (k = offset = 0; k < geometry->mesh->numMeshes; k++) {\n",
 "chain2": "    for (offset = k = 0; k < geometry->mesh->numMeshes; k++) {\n",
 "pre": "    k = 0;\n    offset = k;\n    for (; k < geometry->mesh->numMeshes; k++) {\n",
}
PR = [(), ("opt_dead_assignments",), ("opt_propagation",), ("opt_dead_assignments", "opt_propagation"), ("opt_lifetimes",), ("opt_dead_assignments", "opt_lifetimes")]
REPL = {}
for ln, lv in LV.items():
    for p in PR:
        pre = "".join("#pragma %s off\n" % x for x in p)
        post = "".join("#pragma %s reset\n" % x for x in p)
        REPL[ln + "_" + "_".join(x[4:] for x in p)] = [(L, lv), (SIG, pre + SIG), (END, END + post)]

"""Wave 47 (g3): the W44c determinant spellings re-run on the current source (twelve named results
declared first), for the allocator trace."""
import os
_h = {"__file__": ""}
exec(open(os.path.join("probes", "Game_SonicteamMatrix_W44c.py"), encoding="utf-8").read(), _h)
SCORE = ['fn_8040BCD4']
HEADFN = _h["HEADFN"]; CALL = _h["CALL"]
REPL = {"base": []}
for name, pairs in _h["REPL"].items():
    if not pairs:
        continue
    old, new = pairs[0]
    inl, call = new.split(HEADFN)
    REPL[name] = [(CALL, call)] + ([(HEADFN, inl + HEADFN)] if inl else [])
# row-0 locals kept as locals: scoped pragmas
_TAILS = "    SetValues(m, r00, r01, r02, r03, r10, r11, r12, r13, r20, r21, r22, r23);\n}\n"
C0 = _h["C0"]; C1 = _h["C1"]; C2 = _h["C2"]; TAIL = _h["TAIL"]
OWN = {
    "own_abc": "    float a = M(m, 0, 0);\n    float b = M(m, 0, 1);\n    float cc = M(m, 0, 2);\n",
    "own_cba": "    float cc = M(m, 0, 2);\n    float b = M(m, 0, 1);\n    float a = M(m, 0, 0);\n",
}
for prag in ["opt_propagation", "opt_dead_assignments", "opt_lifetimes", "opt_common_subs"]:
    for base in ["row_locals", "row_locals_rev", "cof_locals", "cof_locals_rev"]:
        REPL[base + "_" + prag] = REPL[base] + [(HEADFN, "#pragma %s off\n" % prag + HEADFN), (_TAILS, _TAILS + "#pragma %s reset\n" % prag)]
    for k, decl in OWN.items():
        body = decl + "    float det = a * (M(m, 1, 1) * M(m, 2, 2) - M(m, 1, 2) * M(m, 2, 1)) + b * (M(m, 1, 2) * M(m, 2, 0) - M(m, 1, 0) * M(m, 2, 2)) + cc * (M(m, 1, 0) * M(m, 2, 1) - M(m, 1, 1) * M(m, 2, 0));\n"
        REPL[k + "_" + prag] = [(CALL, body + TAIL), (HEADFN, "#pragma %s off\n" % prag + HEADFN), (_TAILS, _TAILS + "#pragma %s reset\n" % prag)]
for k, decl in OWN.items():
    body = decl + "    float det = a * (M(m, 1, 1) * M(m, 2, 2) - M(m, 1, 2) * M(m, 2, 1)) + b * (M(m, 1, 2) * M(m, 2, 0) - M(m, 1, 0) * M(m, 2, 2)) + cc * (M(m, 1, 0) * M(m, 2, 1) - M(m, 1, 1) * M(m, 2, 0));\n"
    REPL[k] = [(CALL, body + TAIL)]
# row 0 read through the results' alias c (so row 0 is a common subexpression of the determinant
# and the results), the cofactors through m
_COF = ("(M(m, 1, 1) * M(m, 2, 2) - M(m, 1, 2) * M(m, 2, 1))", "(M(m, 1, 2) * M(m, 2, 0) - M(m, 1, 0) * M(m, 2, 2))", "(M(m, 1, 0) * M(m, 2, 1) - M(m, 1, 1) * M(m, 2, 0))")
_T2 = "    if (det == 0.0f) {\n        return;\n    }\n"
for cdecl in ["const Mtx34f *c = m;", "const Mtx34f *const c = m;"]:
    for rowp in ["c", "m"]:
        for cofp in ["c", "m", "d"]:
            if rowp == cofp:
                continue
            cof = tuple(x.replace("M(m,", "M(%s," % cofp) for x in _COF)
            pre = "    const Mtx34f *d = m;\n" if cofp == "d" else ""
            det = "    float det = M(%s, 0, 0) * %s + M(%s, 0, 1) * %s + M(%s, 0, 2) * %s;\n" % (rowp, cof[0], rowp, cof[1], rowp, cof[2])
            REPL["rowc_%s%s_%d" % (rowp, cofp, "const Mtx34f *const" in cdecl)] = [(CALL, "    %s\n" % cdecl + pre + det + _T2)]
            inl = "inline float DetY(const Mtx34f *r, const Mtx34f *m) {\n    return M(r, 0, 0) * %s + M(r, 0, 1) * %s + M(r, 0, 2) * %s;\n}\n" % _COF
            REPL["rowinl_%s%s_%d" % (rowp, cofp, "const Mtx34f *const" in cdecl)] = [(CALL, "    %s\n" % cdecl + pre + "    float det = DetY(%s, %s);\n" % (rowp, cofp) + _T2), (HEADFN, inl + HEADFN)]
import itertools as _it
_TERMS = ["M(r, 0, 0) * %s" % _COF[0], "M(r, 0, 1) * %s" % _COF[1], "M(r, 0, 2) * %s" % _COF[2]]
_TERMS2 = ["%s * M(r, 0, 0)" % _COF[0], "%s * M(r, 0, 1)" % _COF[1], "%s * M(r, 0, 2)" % _COF[2]]
for tn, terms in (("a", _TERMS), ("b", _TERMS2)):
    for perm in _it.permutations(range(3)):
        inl = "inline float DetY(const Mtx34f *r, const Mtx34f *m) {\n    return %s;\n}\n" % " + ".join(terms[i] for i in perm)
        for cofp in ["m", "d"]:
            pre = "    const Mtx34f *d = m;\n" if cofp == "d" else ""
            REPL["perm_%s%s_%s" % (tn, "".join(map(str, perm)), cofp)] = [(CALL, "    const Mtx34f *c = m;\n" + pre + "    float det = DetY(c, %s);\n" % cofp + _T2), (HEADFN, inl + HEADFN)]
# the determinant evaluated twice (test and reciprocal): row 0 then appears twice too
_INV = "    float inv = 1.0f / det;\n"
for k, (det1, det2) in {
    "twice_mm": ("Determinant(m)", "Determinant(m)"),
    "twice_mc": ("Determinant(m)", "Determinant(c)"),
    "twice_cc": ("Determinant(c)", "Determinant(c)"),
}.items():
    REPL[k] = [(CALL + _INV, "    if (%s == 0.0f) {\n        return;\n    }\n    const Mtx34f *c = m;\n    float inv = 1.0f / %s;\n" % (det1, det2))]
    REPL[k + "_cfirst"] = [(CALL + _INV, "    const Mtx34f *c = m;\n    if (%s == 0.0f) {\n        return;\n    }\n    float inv = 1.0f / %s;\n" % (det1, det2))]

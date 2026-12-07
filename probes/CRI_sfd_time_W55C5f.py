"""fn_803FC728: base as the caller's local through a pointer (W54 pb), unit numbered above rate (wave 55, C5)."""
exec(open("probes/CRI_sfd_time_W54C5j.py").read())
PB = REPL["pb"]
SRC = OLD = None
import re as _re2
_pbnew = PB[0][1]
REPL = {"pb": PB}
HD0 = "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase) {"
assert _pbnew.startswith(HD0)
DECL = "    s32 k;\n    SfdLib *lib;\n"
assert DECL in _pbnew
for pos, extra in (("a", "    s32 unit;\n    s32 k;\n    SfdLib *lib;\n"), ("b", "    s32 k;\n    SfdLib *lib;\n    s32 unit;\n"),):
    for asg in ("top", "lib", "rate"):
        nb = _pbnew.replace(HD0, "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 u0, s32 *pbase) {").replace(DECL, extra, 1)
        if asg == "top":
            nb = nb.replace("    if (hn->flag[14] != 0) {\n        return 1;\n    }\n", "    unit = u0;\n    if (hn->flag[14] != 0) {\n        return 1;\n    }\n", 1)
        elif asg == "lib":
            nb = nb.replace("    lib = &lbl_805CABA8;\n", "    unit = u0;\n    lib = &lbl_805CABA8;\n", 1)
        else:
            nb = nb.replace("    rate = hn->f_0FC0;\n", "    rate = hn->f_0FC0;\n    unit = u0;\n", 1)
        v = [(PB[0][0], nb)] + PB[1:]
        REPL["u%s%s" % (pos, asg)] = v
        REPL["u%s%sP" % (pos, asg)] = v + [("s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n", "#pragma opt_propagation off\ns32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n"), ("s32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n", "#pragma opt_propagation reset\ns32 fn_803FC4F0(SfdHn *hn, s32 t, s32 unit) {\n")]
# unit through a pointer too (a caller local)
nb = PB[0][1]
REPL = {"pb": PB}
_old = PB[0][1]
_hd = "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase) {"
_nr = _old.replace(_hd, "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase, s32 *prate) {")
_nr = _nr.replace("    s32 rate;\n", "", 1)
_nr = _re2.sub(r"\brate\b", "(*prate)", _nr.split("{", 1)[1])
_nr = "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase, s32 *prate) {" + _nr
CALLPB = "    return HnFrameDue(hn, frm->t, frm->unit, &base);\n"
for dn, dec in (("rb", "    s32 rate;\n    s32 base;\n"), ("br", "    s32 base;\n    s32 rate;\n")):
    for an, args in (("1", "&base, &rate"), ):
        v = [(PB[0][0], _nr), (CALLPB, "    return HnFrameDue(hn, frm->t, frm->unit, %s);\n" % args),
             ("s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n    s32 base;\n", "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n" + dec)]
        REPL["r" + dn + an] = PB[:1] + v[1:] if False else [PB[0]] + PB[1:]  # placeholder
        REPL["r" + dn + an] = [(PB[0][0], _nr)] + [(a, b) for (a, b) in PB[1:]] + [(CALLPB, "    return HnFrameDue(hn, frm->t, frm->unit, %s);\n" % args), ("s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n    s32 base;\n", "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n" + dec)]

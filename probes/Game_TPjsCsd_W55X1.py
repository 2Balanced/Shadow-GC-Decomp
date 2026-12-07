"""Wave 55 (X1): fn_8003CEF8. opt_dead_assignments off is what binds the new-expression's
temporary through a virtual register (ADDI v50; MR r4,v50: 3 order rows); without it the address
goes straight to r4. Variants without that pragma.
RESULT: ifret_nv / ifret_v = 0 rows (adopted): operator!= written as Game/csdmProject.cpp's copy
(`if (pa != pb) return true; return false;`), no pragma. Variants below are relative to the wave 54
source (opt_dead_assignments off, `bool valid = ...; if (valid)`, `return pa != pb;`)."""
SCORE = ["fn_8003CEF8"]
HEAD = "#pragma opt_dead_assignments off\n"
TAIL = "#pragma opt_dead_assignments reset\n"
ND = [(HEAD, ""), (TAIL, "")]
def _pr(*ps):
    out = []
    for p in ps:
        out += [(HEAD, HEAD + "#pragma %s\n" % p), (TAIL, TAIL + "#pragma %s reset\n" % p.split()[0])]
    return out
def _np(*ps):
    out = []
    for p in ps:
        out += [(HEAD, "#pragma %s\n" % p), (TAIL, "#pragma %s reset\n" % p.split()[0])]
    return out
V = "        bool valid = tour->GetScene() != lbl_805EE118;\n        if (valid) {\n"
NV = "        if (tour->GetScene() != lbl_805EE118) {\n"
REPL = {
    "base": [],
    "nodead": ND,
    "nd_nv": ND + [(V, NV)],
    "nd_pp": _np("opt_propagation off"),
    "nd_pp_nv": _np("opt_propagation off") + [(V, NV)],
    "nd_lt": _np("opt_lifetimes off"),
    "nd_cs": _np("opt_common_subs off"),
    "nd_pplt": _np("opt_propagation off") + [("#pragma opt_propagation off\n", "#pragma opt_propagation off\n#pragma opt_lifetimes off\n"), ("#pragma opt_propagation reset\n", "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")],
}
# Default pragmas: give the comparison a second use so it is not propagated past the destructor.
BODY = """        bool valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = false;
        }
"""
def _b(new, extra=[]):
    return ND + [(BODY, new)] + extra
REPL.update({
    "else_valid": _b("""        bool valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = valid;
        }
"""),
    "cond": _b("""        bool valid = tour->GetScene() != lbl_805EE118;
        ok = valid ? (u8)(ok & fn_8003D080(set, tour, names[i])) : (u8)false;
"""),
    "cond_nv": _b("""        ok = tour->GetScene() != lbl_805EE118 ? (u8)(ok & fn_8003D080(set, tour, names[i])) : (u8)false;
"""),
    "not_first": _b("""        bool valid = tour->GetScene() != lbl_805EE118;
        if (!valid) {
            ok = false;
        } else {
            ok = ok & fn_8003D080(set, tour, names[i]);
        }
"""),
    "valid_u8_else": _b("""        u8 valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = valid;
        }
"""),
    "and_valid": _b("""        bool valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        }
        ok = ok & valid;
"""),
    "valid_and_ok": _b("""        u8 valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            valid = fn_8003D080(set, tour, names[i]);
        }
        ok = ok & valid;
"""),
})
_IF = """        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = false;
        }
"""
_V = "        bool valid = tour->GetScene() != lbl_805EE118;\n"
REPL.update({
    "keep_copy": _b(_V + "        bool keep = valid;\n" + _IF),
    "else_reset": _b(_V + """        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            valid = false;
            ok = valid;
        }
"""),
    "if_decl": _b("""        if (bool valid = tour->GetScene() != lbl_805EE118) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = false;
        }
"""),
    "else_cs": _b(_V + """        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = valid;
        }
""", _np("opt_common_subs off")),
    "else_and0": _b(_V + """        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = valid & false;
        }
"""),
    "valid_eq_true": _b(_V + _IF.replace("if (valid)", "if (valid == true)")),
    "valid_top": ND + [("    int i;\n    u8 ok = true;\n", "    int i;\n    u8 ok = true;\n    bool valid;\n"), (BODY, "        valid = tour->GetScene() != lbl_805EE118;\n" + _IF.replace("ok = false;", "ok = valid;"))],
    "ok_valid_after": _b(_V + _IF + "        valid = ok;\n"),
})
_IFV = _IF.replace("ok = false;", "ok = valid;")
_NEWT = "        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
_HD = "#pragma opt_dead_assignments off\n"
SV1 = "inline bool SceneValid_(const TPjsSceneTour *t) {\n    return t->GetScene() != lbl_805EE118;\n}\n"
SV2 = "inline bool SceneValid_(const TPjsSceneTour *t) {\n    bool v = t->GetScene() != lbl_805EE118;\n    return v;\n}\n"
OKI = "    int i;\n    u8 ok = true;\n"
REPL.update({
    "ev_inl1": [(_HD, SV1), (TAIL, "")] + [(BODY, "        bool valid = SceneValid_(tour);\n" + _IFV)],
    "ev_inl2": [(_HD, SV2), (TAIL, "")] + [(BODY, "        bool valid = SceneValid_(tour);\n" + _IFV)],
    "ev_tourtop": ND + [(OKI, OKI + "    TPjsSceneTour *tour;\n"), (_NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _V + _IFV)],
    "ev_tourtop0": ND + [(OKI, "    TPjsSceneTour *tour;\n" + OKI), (_NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _V + _IFV)],
    "ev_tourtop1": ND + [(OKI, "    int i;\n    TPjsSceneTour *tour;\n    u8 ok = true;\n"), (_NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _V + _IFV)],
    "ev_tsplit": ND + [(_NEWT, "        TPjsSceneTour *tour;\n        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _V + _IFV)],
    "ev_vfirst": ND + [(_NEWT, "        bool valid;\n" + _NEWT), (BODY, "        valid = tour->GetScene() != lbl_805EE118;\n" + _IFV)],
})
_IFV2 = _IFV.replace("        if (valid) {\n", "")
REPL.update({
    "ev_one": ND + [(_NEWT, "        TPjsSceneTour *tour;\n"), (BODY, "        bool valid = (tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i])))->GetScene() != lbl_805EE118;\n" + _IFV)],
    "ev_cond_assign": ND + [(_NEWT, _NEWT + "        bool valid;\n"), (BODY, "        if ((valid = tour->GetScene() != lbl_805EE118) != 0) {\n" + _IFV2)],
    "ev_cond_assign2": ND + [(_NEWT, _NEWT + "        bool valid;\n"), (BODY, "        if (valid = tour->GetScene() != lbl_805EE118) {\n" + _IFV2)],
})
for _p in ("opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_dead_code off",
           "opt_unroll_loops off", "opt_strength_reduction_strict on", "optimize_for_size on", "opt_vectorize_loops off"):
    REPL["nd_" + _p.split()[0][4:]] = _np(_p)
    REPL["ev_" + _p.split()[0][4:]] = _np(_p) + [(BODY, _V + _IFV)]
REPL.update({
    "blk_scene": _b("""        bool valid;
        {
            RCPtr<CScene> scene = tour->GetScene();
            valid = scene != lbl_805EE118;
        }
""" + _IF),
    "blk_scene_init": _b("""        bool valid;
        {
            RCPtr<CScene> scene(tour->GetScene());
            valid = scene != lbl_805EE118;
        }
""" + _IF),
    "blk_scene_dd": [(BODY, """        bool valid;
        {
            RCPtr<CScene> scene = tour->GetScene();
            valid = scene != lbl_805EE118;
        }
""" + _IF)],
    "ev_andeq": _b(_V + _IFV.replace("ok = ok & fn", "ok &= fn")),
})
REPL["else_cs"] = _np("opt_common_subs off") + [(BODY, _V + _IFV)]
REPL["else_pp"] = _np("opt_propagation off") + [(BODY, _V + _IFV)]
NTL = ("inline TPjsSceneTour *NewTour_(CSceneList *l, const char *name) {\n"
       "    return new TPjsSceneTour(fn_8036F470(l, name));\n}\n")
NTL2 = ("inline TPjsSceneTour *NewTour_(CSceneList *l, const char *name) {\n"
        "    TPjsSceneTour *t = new TPjsSceneTour(fn_8036F470(l, name));\n    return t;\n}\n")
for _n, _f in (("ntl", NTL), ("ntl2", NTL2)):
    REPL[_n + "_dd"] = [(_HD, _f + _HD), (_NEWT, "        TPjsSceneTour *tour = NewTour_(list.Get(), names[i]);\n")]
    REPL[_n + "_ev"] = [(_HD, _f), (TAIL, ""), (_NEWT, "        TPjsSceneTour *tour = NewTour_(list.Get(), names[i]);\n"), (BODY, _V + _IFV)]
    REPL[_n + "_nd"] = [(_HD, _f), (TAIL, ""), (_NEWT, "        TPjsSceneTour *tour = NewTour_(list.Get(), names[i]);\n")]
REPL.update({
    "elseif_not": _b(_V + """        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else if (!valid) {
            ok = false;
        }
"""),
    "and_and": _b(_V + _IF.replace("if (valid)", "if (valid && valid)")),
    "or_or": _b(_V + _IF.replace("if (valid)", "if (valid || valid)")),
    "keep_self": _b(_V + "        bool keep = valid;\n        keep = keep;\n" + _IF),
    "if0": _b(_V + _IF.replace("            ok = false;\n", "            ok = false;\n            if (0) {\n                ok = valid;\n            }\n")),
    "valid_valid": _b("        bool valid = tour->GetScene() != lbl_805EE118;\n        valid = valid;\n" + _IF),
    "else_ok_valid_not": _b(_V + _IF.replace("ok = false;", "ok = !valid && valid;")),
    "else_valid_ne": _b(_V + _IF.replace("ok = false;", "ok = valid != valid;")),
})
REPL.update({
    "c1": _b(_V + "        ok = valid ? (u8)(ok & fn_8003D080(set, tour, names[i])) : (u8)valid;\n"),
    "c2": _b(_V + "        ok = valid ? ok & fn_8003D080(set, tour, names[i]) : valid;\n"),
    "c3": _b(_V + "        ok = !valid ? valid : ok & fn_8003D080(set, tour, names[i]);\n"),
    "c6": _b(_V + "        ok = valid ? (u8)(ok & fn_8003D080(set, tour, names[i])) : (u8)(valid != 0);\n"),
})
_LOOP = "    for (i = 0; i < count; i++) {\n"
REPL.update({
    "exp_pre": [(_LOOP, "    if (count < 0) {\n        new TPjsSceneTour(fn_8036F470(0, \"\"));\n    }\n" + _LOOP)],
    "exp_post": [("    return ok;\n}\n\n#pragma opt_dead_assignments reset", "    if (count < 0) {\n        new TPjsSceneTour(fn_8036F470(0, \"\"));\n    }\n    return ok;\n}\n\n#pragma opt_dead_assignments reset")],
})
for _t in ("char", "signed char", "s8", "unsigned char", "int"):
    _k = _t.replace(" ", "")
    REPL["ty_dd_" + _k] = [(_V, _V.replace("bool valid", _t + " valid"))]
    REPL["ty_ev_" + _k] = _b(_V.replace("bool valid", _t + " valid") + _IFV)
_NE = "template <class T> inline bool operator!=(const RCPtr<T> &a, const RCPtr<T> &b) {\n"
_NEI = "template <class T> inline int operator!=(const RCPtr<T> &a, const RCPtr<T> &b) {\n"
REPL.update({
    "nei_dd": [(_NE, _NEI)],
    "nei_ev": _b(_V + _IFV, [(_NE, _NEI)]),
    "nei_dd_int": [(_NE, _NEI), (_V, _V.replace("bool valid", "int valid"))],
    "nei_ev_int": _b(_V.replace("bool valid", "int valid") + _IFV, [(_NE, _NEI)]),
    "nei_nd": ND + [(_NE, _NEI)],
})
for _rt in ("u8", "unsigned int", "long", "short", "char", "s32", "u32"):
    for _vt in ("bool", "u8"):
        _k = "rt_%s_%s" % (_rt.replace(" ", ""), _vt)
        _ne = _NE.replace("inline bool operator", "inline %s operator" % _rt)
        REPL[_k + "_ev"] = _b(_V.replace("bool valid", _vt + " valid") + _IFV, [(_NE, _ne)])
        REPL[_k + "_dd"] = [(_NE, _ne), (_V, _V.replace("bool valid", _vt + " valid"))]
_VG = "        bool valid = tour->GetScene().Get() != lbl_805EE118.Get();\n"
REPL.update({
    "g_ev": _b(_VG + _IFV),
    "g_nd": _b(_VG + _IF),
    "g_dd": [(_V, _VG)],
})
_VX = {
    "castb": "        bool valid = (bool)(tour->GetScene() != lbl_805EE118);\n",
    "noteq": "        bool valid = !(tour->GetScene() == lbl_805EE118);\n",
    "tern": "        bool valid = tour->GetScene() != lbl_805EE118 ? true : false;\n",
    "nefalse": "        bool valid = (tour->GetScene() != lbl_805EE118) != false;\n",
    "eqtrue": "        bool valid = (tour->GetScene() != lbl_805EE118) == true;\n",
    "cbool": "        const bool valid = tour->GetScene() != lbl_805EE118;\n",
    "notnot": "        bool valid = !!(tour->GetScene() != lbl_805EE118);\n",
}
for _k, _d in _VX.items():
    REPL["vx_%s_ev" % _k] = _b(_d + _IFV)
    REPL["vx_%s_nd" % _k] = _b(_d + _IF)
_TERN = "        bool valid = tour->GetScene() != lbl_805EE118 ? true : false;\n"
_NEBODY = "    return pa != pb;\n}\n\ninline int operator==(const UnkCsdHandle_80042DF0"
REPL.update({
    "t1": _b(_TERN + _IF, [(_NE, _NEI)]),
    "t2": _b("        bool valid = tour->GetScene().Get() != lbl_805EE118.Get() ? true : false;\n" + _IF),
    "t3": _b(_V + _IF, [(_NEBODY, _NEBODY.replace("return pa != pb;", "return pa != pb ? true : false;"))]),
    "t4": _b("        bool valid = tour->GetScene() != lbl_805EE118 ? 1 : 0;\n" + _IF),
    "t5": _b("        u8 valid = tour->GetScene() != lbl_805EE118 ? true : false;\n" + _IF),
    "t6": _b(_TERN + _IF, [(_NE, _NE.replace("inline bool", "inline u8"))]),
    "t7": _b("        bool valid = (tour->GetScene() != lbl_805EE118) ? (bool)1 : (bool)0;\n" + _IF),
    "t8": _b(_V + _IF.replace("if (valid)", "if (valid ? true : false)")),
})
for _k, _op in (("and1", "& 1"), ("or0", "| 0"), ("xor0", "^ 0"), ("plus0", "+ 0")):
    REPL["ar_" + _k] = _b("        bool valid = (tour->GetScene() != lbl_805EE118) %s;\n" % _op + _IF)
    REPL["art_" + _k] = _b("        bool valid = (tour->GetScene() != lbl_805EE118) %s ? true : false;\n" % _op + _IF)
REPL["ifelse_assign"] = _b("""        bool valid;
        if (tour->GetScene() != lbl_805EE118) {
            valid = true;
        } else {
            valid = false;
        }
""" + _IF)
_C = "(tour->GetScene() != lbl_805EE118)"
_VY = {
    "a": "(int)%s ? true : false" % _C,
    "b": "(u8)%s ? true : false" % _C,
    "c": "%s != 0 ? true : false" % _C,
    "d": "!%s ? false : true" % _C,
    "e": "(%s ? 1 : 0) != 0" % _C,
    "f": "(%s ? true : false) ? true : false" % _C,
    "h": "%s && true" % _C,
    "i": "true && %s" % _C,
    "j": "%s || false" % _C,
    "k": "%s ? (bool)true : (bool)false" % _C,
    "l": "(bool)(%s ? 1 : 0)" % _C,
    "m": "%s ? true : %s" % (_C, "false"),
}
for _k, _e in _VY.items():
    REPL["vy_" + _k] = _b("        bool valid = %s;\n" % _e + _IF)
_TERNA = "        valid = tour->GetScene() != lbl_805EE118 ? true : false;\n"
REPL.update({
    "tt_top": ND + [(OKI, OKI + "    bool valid;\n"), (BODY, _TERNA + _IF)],
    "tt_top0": ND + [(OKI, "    bool valid;\n" + OKI), (BODY, _TERNA + _IF)],
    "tt_topf": ND + [(OKI, OKI + "    bool valid = false;\n"), (BODY, _TERNA + _IF)],
    "tt_direct": _b("        bool valid(tour->GetScene() != lbl_805EE118 ? true : false);\n" + _IF),
    "tt_split": _b("        bool valid;\n" + _TERNA + _IF),
    "tt_vfirst": ND + [(_NEWT, "        bool valid;\n" + _NEWT), (BODY, _TERNA + _IF)],
})
_IFB = _IF.replace("        if (valid) {\n", "")
REPL.update({
    "ca1": _b("        bool valid;\n        if ((valid = tour->GetScene() != lbl_805EE118 ? true : false)) {\n" + _IFB),
    "ca2": _b("        bool valid;\n        if ((valid = tour->GetScene() != lbl_805EE118) != false) {\n" + _IFB),
    "ca3": _b("        if (tour->GetScene() != lbl_805EE118 ? true : false) {\n" + _IFB),
    "ca4": _b("        bool keep;\n        bool valid = keep = tour->GetScene() != lbl_805EE118 ? true : false;\n" + _IF),
    "ca5": _b("        bool keep;\n        bool valid = (keep = tour->GetScene() != lbl_805EE118) ? true : false;\n" + _IF),
})
_CA3 = "        if (tour->GetScene() != lbl_805EE118 ? true : false) {\n" + _IFB
K1 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    return p;\n}\n"
KW1 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    p = static_cast<TPjsSceneTour *>(p);\n    return p;\n}\n"
KW2 = "inline TPjsSceneTour *KeepTour_(TPjsSceneTour *p) {\n    TPjsSceneTour *q = p;\n    return q;\n}\n"
KW3 = "inline void SetTour_(TPjsSceneTour *&t, TPjsSceneTour *p) {\n    t = p;\n}\n"
_KN = "        TPjsSceneTour *tour = KeepTour_(new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n"
for _n, _k in (("k1", K1), ("kw1", KW1), ("kw2", KW2)):
    REPL["c3_" + _n] = [(_HD, _k), (TAIL, ""), (_NEWT, _KN), (BODY, _CA3)]
    REPL["c3_%s_after" % _n] = [(_HD, _k), (TAIL, ""), (_NEWT, _NEWT + "        tour = KeepTour_(tour);\n"), (BODY, _CA3)]
    REPL["c3_%s_call" % _n] = [(_HD, _k), (TAIL, ""), (BODY, _CA3.replace("if (tour->", "if (KeepTour_(tour)->"))]
REPL["c3_kw3"] = [(_HD, KW3), (TAIL, ""), (_NEWT, "        TPjsSceneTour *tour;\n        SetTour_(tour, new TPjsSceneTour(fn_8036F470(list.Get(), names[i])));\n"), (BODY, _CA3)]
REPL["c3"] = _b(_CA3)
_VP = "        void *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"
_CA3V = _CA3.replace("if (tour->", "if (((TPjsSceneTour *)tour)->").replace("fn_8003D080(set, tour,", "fn_8003D080(set, (TPjsSceneTour *)tour,")
_CA3C = _CA3.replace("if (tour->", "if (((const TPjsSceneTour *)tour)->").replace("fn_8003D080(set, tour,", "fn_8003D080(set, (TPjsSceneTour *)tour,")
REPL.update({
    "cse_void": _b(_CA3V, [(_NEWT, _VP)]),
    "cse_cast_same": _b(_CA3.replace("if (tour->", "if (((TPjsSceneTour *)tour)->").replace("fn_8003D080(set, tour,", "fn_8003D080(set, (TPjsSceneTour *)tour,")),
    "cse_const": _b(_CA3C),
    "cse_void_v": _b(_V.replace("tour->", "((TPjsSceneTour *)tour)->") + _IF.replace("fn_8003D080(set, tour,", "fn_8003D080(set, (TPjsSceneTour *)tour,"), [(_NEWT, _VP)]),
})
_VZ = {
    "ff_t": "(%s & 0xFF) ? true : false" % _C,
    "ff": "%s & 0xFF" % _C,
    "andtrue_t": "(%s & true) ? true : false" % _C,
    "u8c": "(u8)%s" % _C,
    "and1": "%s & 1" % _C,
    "neg_t": "(-%s) ? true : false" % _C,
    "notnot_t": "(!!%s) ? true : false" % _C,
    "sub0_t": "(%s - 0) ? true : false" % _C,
    "mul1_t": "(%s * 1) ? true : false" % _C,
}
for _k, _e in _VZ.items():
    REPL["vz_" + _k] = _b("        bool valid = %s;\n" % _e + _IF)
REPL.update({
    "w1": _b("        bool valid = (0, %s ? true : false);\n" % _C + _IF),
    "w2": _b("        bool keep;\n        bool valid = (keep = %s) ? true : false;\n" % _C + _IF),
    "w3": _b("        bool keep;\n        if ((keep = %s) ? true : false) {\n" % _C + _IFB),
    "w4": _b("        bool keep;\n        if (keep = %s ? true : false) {\n" % _C + _IFB),
    "w5": _b("        bool valid;\n        if ((valid = %s ? true : false) != false) {\n" % _C + _IFB),
    "w6": _b("        if (!(%s ? false : true)) {\n" % _C + _IFB),
    "w7": _b("        if ((%s ? true : false) != false) {\n" % _C + _IFB),
    "w8": _b("        if ((%s ? true : false) == true) {\n" % _C + _IFB),
})
_MS = {"m1": "& 0xFFFFFFFF", "m2": ">> 0", "m3": "<< 0", "m4": "& ~0", "m5": "& 3", "m6": "& 0x7F", "m7": "& -1", "m8": "& 0xFF", "m9": "& 0xFFFF", "m10": "& 2"}
for _k, _m in _MS.items():
    REPL["ms_" + _k] = _b("        if ((%s %s) ? true : false) {\n" % (_C, _m) + _IFB)
REPL["ms_eq1"] = _b("        if (((%s & 1) == 1) ? true : false) {\n" % _C + _IFB)
REPL["ms_and1_if"] = _b("        if ((%s & 1) ? true : false) {\n" % _C + _IFB)
_LOOPB = """    for (i = 0; i < count; i++) {
        TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));
        bool valid = tour->GetScene() != lbl_805EE118;
        if (valid) {
            ok = ok & fn_8003D080(set, tour, names[i]);
        } else {
            ok = false;
        }
    }
"""
REPL["forinc"] = ND + [(_LOOPB, """    TPjsSceneTour *tour;
    for (i = 0; i < count; ok = (tour->GetScene() != lbl_805EE118 ? true : false) ? (u8)(ok & fn_8003D080(set, tour, names[i])) : (u8)false, i++) {
        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));
    }
""")]
HDR = {}
FREE_NE = ("template <class T> inline bool operator!=(const RCPtr<T> &a, const RCPtr<T> &b) {\n"
           "    T *pa = a.m_object != 0 ? a.m_object->m_object : 0;\n"
           "    T *pb = b.m_object != 0 ? b.m_object->m_object : 0;\n"
           "    return pa != pb;\n}\n")
_G = "    T *Get() const {\n"
HDR["c3_memne"] = {"Game/CsdRCPtr.h": [(_G, "    bool operator!=(const RCPtr &b) const {\n        T *pa = m_object != 0 ? m_object->m_object : 0;\n        T *pb = b.m_object != 0 ? b.m_object->m_object : 0;\n        return pa != pb;\n    }\n" + _G)]}
REPL["c3_memne"] = _b(_CA3, [(FREE_NE, "")])
HDR["c3_memne_t"] = {"Game/CsdRCPtr.h": [(_G, "    bool operator!=(const RCPtr &b) const {\n        T *pa = m_object != 0 ? m_object->m_object : 0;\n        T *pb = b.m_object != 0 ? b.m_object->m_object : 0;\n        return pa != pb ? true : false;\n    }\n" + _G)]}
REPL["c3_memne_t"] = _b(_IF.replace("if (valid)", "if (tour->GetScene() != lbl_805EE118)"), [(FREE_NE, "")])
REPL["c3_free_t"] = _b(_IF.replace("if (valid)", "if (tour->GetScene() != lbl_805EE118)"), [(FREE_NE, FREE_NE.replace("return pa != pb;", "return pa != pb ? true : false;"))])
REPL.update({
    "c3_regtour": _b(_CA3, [(_NEWT, "        register TPjsSceneTour *tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]),
    "c3_regvalid": _b("        register bool valid = %s ? true : false;\n" % _C + _IF),
    "c3_voidc": _b(_CA3V, [(_NEWT, "        void *const tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n")]),
    "c3_voidtop": ND + [(OKI, OKI + "    void *tour;\n"), (_NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _CA3V)],
    "c3_voidtop0": ND + [(OKI, "    void *tour;\n" + OKI), (_NEWT, "        tour = new TPjsSceneTour(fn_8036F470(list.Get(), names[i]));\n"), (BODY, _CA3V)],
})
for _p in ("opt_common_subs off", "opt_lifetimes off", "opt_loop_invariants off", "opt_strength_reduction off", "opt_pointer_analysis on", "opt_dead_code off", "opt_unroll_loops off"):
    REPL["c3p_" + _p.split()[0][4:]] = _np(_p) + [(BODY, _CA3)]
REPL["c3p_cslt"] = _np("opt_common_subs off", ) + [(BODY, _CA3), ("#pragma opt_common_subs off\n", "#pragma opt_common_subs off\n#pragma opt_lifetimes off\n"), ("#pragma opt_common_subs reset\n", "#pragma opt_common_subs reset\n#pragma opt_lifetimes reset\n")]
_NEIF = FREE_NE.replace("    return pa != pb;\n", "    if (pa != pb) {\n        return true;\n    }\n    return false;\n")
REPL["ifret_v"] = _b(_V + _IF, [(FREE_NE, _NEIF)])
REPL["ifret_nv"] = _b(_IF.replace("if (valid)", "if (tour->GetScene() != lbl_805EE118)"), [(FREE_NE, _NEIF)])
REPL["ifret_dd"] = [(FREE_NE, _NEIF)]

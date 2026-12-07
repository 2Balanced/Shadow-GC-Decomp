"""Wave 55 (R4): fn_80443A74. colsim: the first run loop's counter numbered with the function's
locals above deltaNormals (v44 -> 48.5..76.5): run as a function-level local of loop 1."""
SCORE = ["fn_80443A74"]
L1 = """                if (target->m_flags & 2) {
                    u32 run = 0;
                    u32 point = run;
                    u32 k = 0;
                    for (; run < target->m_runsSize; run++) {"""
DECLS = ["    R1DMorphAtomicData *atomicData;\n", "    R1DMorphGeometryData *data;\n", "    R1Geometry *geometry;\n", "    R1DMorphTarget *target;\n",
         "    R1V3d *vertices;\n", "    R1V3d *normals;\n", "    u8 *preLitLum;\n", "    float *texCoords;\n", "    R1V3d *deltaVertices;\n",
         "    R1V3d *deltaNormals;\n", "    u8 *deltaPreLitLum;\n", "    float *deltaTexCoords;\n", "    u32 i;\n"]
FORMS = {
 "a": """                if (target->m_flags & 2) {
                    u32 point;
                    u32 k = 0;
                    run = 0;
                    point = run;
                    for (; run < target->m_runsSize; run++) {""",
 "b": """                if (target->m_flags & 2) {
                    u32 point = 0;
                    u32 k = 0;
                    for (run = 0; run < target->m_runsSize; run++) {""",
 "c": """                if (target->m_flags & 2) {
                    u32 point;
                    u32 k = 0;
                    point = run = 0;
                    for (; run < target->m_runsSize; run++) {""",
}
REPL = {}
for fk, f in FORMS.items():
    for pos in range(len(DECLS)):
        d = DECLS[pos]
        REPL["%s_%d" % (fk, pos)] = [(d, "    u32 run;\n" + d), (L1, f)]
def lp(flag, form):
    old = """                if (target->m_flags & %s) {
                    u32 run = 0;
                    u32 point = run;
                    u32 k = 0;
                    for (; run < target->m_runsSize; run++) {""" % flag
    return (old, FORMS[form].replace("m_flags & 2)", "m_flags & %s)" % flag))
for f1 in "abc":
    for f2 in "abc":
        REPL["all_%s%s" % (f1, f2)] = [(DECLS[8], "    u32 run;\n" + DECLS[8]), (L1, FORMS[f1])] + [lp(fl, f2) for fl in ("0x10", "8", "4")]
        REPL["all_%s%s_top" % (f1, f2)] = [(DECLS[0], "    u32 run;\n" + DECLS[0]), (L1, FORMS[f1])] + [lp(fl, f2) for fl in ("0x10", "8", "4")]
# loops 2-4 as static inlines (their counters expansion locals, so the second zero is a copy)
ANCH = "/* The atomic's render callback:"
def _block(flag):
    import re as _re
    src = open("src/RenderWare/RpDMorph.c", encoding="utf-8").read()
    start = src.index("                if (target->m_flags & %s) {\n" % flag)
    end = src.index("\n                }\n", start) + len("\n                }\n")
    return src[start:end]
_B2, _B3, _B4 = _block("0x10"), _block("8"), _block("4")
def _inner(blk):
    lines = blk.splitlines()[1:-1]
    return "".join(l[16:] + "\n" for l in lines)
_INL = {
 "n": ("static inline void R1DMorphAddNormals(R1DMorphTarget *target, R1V3d *normals, R1V3d *deltaNormals, float delta) {\n", "R1DMorphAddNormals(target, normals, deltaNormals, delta)"),
 "p": ("static inline void R1DMorphAddPreLit(R1DMorphTarget *target, u8 *preLitLum, u8 *deltaPreLitLum, R1DMorphGeometryData *data, R1DMorphAtomicData *atomicData, u32 i) {\n", "R1DMorphAddPreLit(target, preLitLum, deltaPreLitLum, data, atomicData, i)"),
 "t": ("static inline void R1DMorphAddTexCoords(R1DMorphTarget *target, float *texCoords, float *deltaTexCoords, float delta) {\n", "R1DMorphAddTexCoords(target, texCoords, deltaTexCoords, delta)"),
}
_BL = {"n": (_B2, "0x10"), "p": (_B3, "8"), "t": (_B4, "4")}
def inl_variant(keys):
    rep = [(DECLS[8], "    u32 run;\n" + DECLS[8]), (L1, FORMS["a"])]
    defs = ""
    for k in keys:
        blk, fl = _BL[k]
        defs += _INL[k][0] + _inner(blk) + "}\n\n"
        rep.append((blk, "                if (target->m_flags & %s) {\n                    %s;\n                }\n" % (fl, _INL[k][1])))
    rep.insert(0, (ANCH, defs + ANCH))
    return rep
for ks in ("n", "p", "t", "np", "nt", "pt", "npt"):
    REPL["inl_" + ks] = inl_variant(ks)
_T_BODY = """    for (; run < target->m_runsSize; run++) {
        u8 code = target->m_runs[run];
        if (code & 0x80) {
JDECL            for (J = 0; J < (target->m_runs[run] & 0x7F); J++) {
                texCoords[point * 2] += delta * deltaTexCoords[k * 2];
                texCoords[point * 2 + 1] += delta * deltaTexCoords[k * 2 + 1];
                point++;
                k++;
            }
        } else {
            point += code & 0x7F;
        }
    }
}

"""
import itertools as _it2
_TV = {}
_D = {"run": "    u32 run = 0;\n", "point": "    u32 point = run;\n", "k": "    u32 k = 0;\n", "j": "    u8 j;\n"}
for _perm in _it2.permutations(["run", "point", "k", "j"]):
    if _perm.index("run") > _perm.index("point"):
        continue
    decl = "".join(_D[n] for n in _perm)
    _TV["top_" + "".join(n[0] for n in _perm)] = ("float delta", "delta", decl, _T_BODY.replace("JDECL", "").replace("J ", "j ").replace("J++", "j++").replace("(J =", "(j =").replace("; J <", "; j <"))
_pdecl = "    u32 run = 0;\n    u32 point = run;\n    u32 k = 0;\n"
_TV["ptr"] = ("float delta, u8 *pj", "delta, &j4", _pdecl, _T_BODY.replace("JDECL", "").replace("J", "*pj"))
_TV["ptr2"] = ("u8 *pj, float delta", "&j4, delta", _pdecl, _T_BODY.replace("JDECL", "").replace("J", "*pj"))
_TV["byval"] = ("float delta, u8 j", "delta, 0", _pdecl, _T_BODY.replace("JDECL", "").replace("J", "j"))
for _k, (_pd, _pa, _decl, _body) in _TV.items():
    _defs = "static inline void R1DMorphAddTexCoords(R1DMorphTarget *target, float *texCoords, float *deltaTexCoords, %s) {\n" % _pd + _decl + _body
    rep = [(DECLS[8], "    u32 run;\n" + DECLS[8]), (L1, FORMS["a"]), (ANCH, _defs + ANCH),
           (_B4, "                if (target->m_flags & 4) {\n                    R1DMorphAddTexCoords(target, texCoords, deltaTexCoords, %s);\n                }\n" % _pa)]
    if "j4" in _pa:
        rep.append((DECLS[12], DECLS[12] + "    u8 j4;\n"))
    REPL["t_" + _k] = rep
def lpx(flag, newhead):
    old = """                if (target->m_flags & %s) {
                    u32 run = 0;
                    u32 point = run;
                    u32 k = 0;
                    for (; run < target->m_runsSize; run++) {""" % flag
    return (old, "                if (target->m_flags & %s) {\n" % flag + newhead)
_HEADS = {
 "rp": "                    u32 k = 0;\n                    run = 0;\n                    point = 0;\n                    for (; run < target->m_runsSize; run++) {",
 "pr": "                    u32 k = 0;\n                    point = 0;\n                    run = 0;\n                    for (; run < target->m_runsSize; run++) {",
 "rcp": "                    u32 k = 0;\n                    run = 0;\n                    point = run;\n                    for (; run < target->m_runsSize; run++) {",
 "for": "                    u32 k = 0;\n                    point = 0;\n                    for (run = 0; run < target->m_runsSize; run++) {",
 "rpk": "                    run = 0;\n                    point = 0;\n                    k = 0;\n                    for (; run < target->m_runsSize; run++) {",
 "krp": "                    k = 0;\n                    run = 0;\n                    point = 0;\n                    for (; run < target->m_runsSize; run++) {",
}
for _hk, _h in _HEADS.items():
    for _dk, _dd in (("rp", "    u32 run;\n    u32 point;\n"), ("pr", "    u32 point;\n    u32 run;\n"), ("rpk", "    u32 run;\n    u32 point;\n    u32 k;\n")):
        if ("k" in _hk) != ("k" in _dk):
            continue
        for _pos in (0, 8, 12):
            rep = [(DECLS[_pos], _dd + DECLS[_pos])] + [lpx(fl, _h) for fl in ("2", "0x10", "8", "4")]
            REPL["sh_%s_%s_%d" % (_hk, _dk, _pos)] = rep
_BASE = REPL["sh_rp_rp_8"]
_FORH = "; j < (target->m_runs[run] & 0x7F); j++) {"
def incr(hdr, keep_point):
    # rewrite every inner loop: header increments and the body's point++/k++
    def f(text):
        t = text.replace(_FORH, "; j < (target->m_runs[run] & 0x7F); %s) {" % hdr)
        t = t.replace("                                point++;\n                                k++;\n", "                                point++;\n" if keep_point else "")
        return t
    return f
_SRC = open("src/RenderWare/RpDMorph.c", encoding="utf-8").read()
_s0 = _SRC.index("R1Atomic *fn_80443A74(")
_s1 = _SRC.index("u8 *fn_80443FE0(")
_FN = _SRC[_s0:_s1]
for _name, _hdr, _kp in (("jk", "j++, k++", True), ("jpk", "j++, point++, k++", False), ("pjk", "point++, j++, k++", False), ("kj", "k++, j++", True), ("pkj", "point++, k++, j++", False)):
    # apply to the base variant text: base replacements first, then the function rewrite
    REPL["inc_" + _name] = _BASE + [(_FN, incr(_hdr, _kp)(_FN))]
_PK = "                                point++;\n                                k++;\n"
for _name, _hdr, _kp in (("jk", "j++, k++", True), ("jpk", "j++, point++, k++", False), ("pjk", "point++, j++, k++", False), ("kj", "k++, j++", True), ("pkj", "point++, k++, j++", False)):
    rep = list(_BASE)
    for _n in range(4):
        rep.append((_FORH, "; j < (target->m_runs[run] & 0x7F); %s) {" % _hdr))
        rep.append((_PK, "                                point++;\n" if _kp else ""))
    REPL["inc_" + _name] = rep
_JK = REPL["inc_jk"]
_CH = "                                u8 *change = &deltaPreLitLum[k * 4];\n"
_CO = "                                u8 *colour = &preLitLum[point * 4];\n"
_CU = "                                float current = data->m_currentValues[i];\n"
_VA = "                                float value = atomicData->m_values[i];\n"
_ALL = _CH + _CO + _CU + _VA
import itertools as _it3
for _perm in _it3.permutations([("h", _CH), ("o", _CO), ("c", _CU), ("v", _VA)]):
    nm = "".join(p[0] for p in _perm)
    if nm == "hocv":
        continue
    REPL["ord_" + nm] = _JK + [(_ALL, "".join(p[1] for p in _perm))]
_L3BODY_OLD = _CU + _VA
_SP = {
 "one": "                                float current = data->m_currentValues[i], value = atomicData->m_values[i];\n",
 "ptr": "                                float current = *(data->m_currentValues + i);\n                                float value = *(atomicData->m_values + i);\n",
 "noloc": "#define current (data->m_currentValues[i])\n#define value (atomicData->m_values[i])\n",
 "decl": "                                float current;\n                                float value;\n                                current = data->m_currentValues[i];\n                                value = atomicData->m_values[i];\n",
 "declvc": "                                float current;\n                                float value;\n                                value = atomicData->m_values[i];\n                                current = data->m_currentValues[i];\n",
}
for _k, _v in _SP.items():
    rep = _JK + [(_L3BODY_OLD, _v)]
    if _k == "noloc":
        rep.append(("                                point++;\n                            }\n                        } else {\n                            point += code & 0x7F;\n                        }\n                    }\n                }\n                if (target->m_flags & 4)",
                    "                                point++;\n                            }\n                        } else {\n                            point += code & 0x7F;\n                        }\n                    }\n                }\n#undef current\n#undef value\n                if (target->m_flags & 4)"))
    REPL["sp_" + _k] = rep
def _ops(fmt):
    rep = []
    for nm, op in (("current", "-="), ("value", "+=")):
        for c in (3, 2, 1, 0):
            old = "                                colour[%d] %s (s32)(%s * change[%d]) & 0xFF;\n" % (c, op, nm, c)
            rep.append((old, "                                " + fmt.format(c=c, op=op, nm=nm, o=op[0]) + "\n"))
    return rep
_F = {
 "F1": "colour[{c}] = colour[{c}] {o} ((s32)({nm} * change[{c}]) & 0xFF);",
 "F2": "colour[{c}] {op} (u8)(s32)({nm} * change[{c}]);",
 "F3": "colour[{c}] {op} (u8)({nm} * change[{c}]);",
 "F4": "colour[{c}] = (u8)(colour[{c}] {o} ((s32)({nm} * change[{c}]) & 0xFF));",
 "F5": "colour[{c}] = (s32)colour[{c}] {o} ((s32)({nm} * change[{c}]) & 0xFF);",
 "F6": "colour[{c}] {op} (u32)(s32)({nm} * change[{c}]) & 0xFF;",
 "F7": "colour[{c}] {op} (s32)({nm} * (f32)change[{c}]) & 0xFF;",
 "F8": "colour[{c}] {op} (s32)({nm} * change[{c}]) & 0xFFu;",
}
for _k, _f in _F.items():
    REPL["st_" + _k] = _JK + _ops(_f)

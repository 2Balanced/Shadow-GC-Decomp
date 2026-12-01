# Written against the pre-wave-49 dct.c (DctMatrix struct); kept as the record of the shapes tried.
# Wave 49 (agent c4): fn_803D2AF8's row pointer (retail addi r28,r31,0).
NL = chr(10)
_SRC = open("src/CRI/dct.c", encoding="utf-8").read()
_i = _SRC.index("static inline DctMatrix *DctVersion(void) {")
_E = "#pragma opt_propagation reset" + NL
_j = _SRC.index(_E, _i) + len(_E)
_OLD = _SRC[_i:_j]
_k = _OLD.index("#pragma opt_propagation off" + NL)
_INL = _OLD[:_k]
_FN = _OLD[_k:]
_CUR = _FN[_FN.index("{" + NL) + 2:_FN.rindex("}")]


def _fn(body, prag):
    pre = post = ""
    for p in prag:
        pre += "#pragma %s off\n" % p
        post += "#pragma %s reset\n" % p
    return pre + "void fn_803D2AF8(void) {\n" + body + "}\n" + post


def _inl(ret, retexpr):
    return _INL.replace("static inline DctMatrix *DctVersion", "static inline " + ret + "DctVersion").replace(
        "    return m;", "    return " + retexpr + ";")


INIT = "    m = DctVersion();\n    pc = m->c[0];\n    pt = m->ct[0];\n"
assert INIT in _CUR
V = {
    "r1": (_inl("double *", "m->c[0]"), _CUR.replace(INIT, "    pc = DctVersion();\n    pt = pc + 64;\n")),
    "r2": (_inl("double *", "&m->c[0][0]"), _CUR.replace(INIT, "    pc = DctVersion();\n    pt = pc + 64;\n")),
    "r3": (_inl("double *", "(double *)m"), _CUR.replace(INIT, "    pc = DctVersion();\n    pt = pc + 64;\n")),
    "r4": (_INL, _CUR.replace(INIT, "    m = DctVersion();\n    pc = (double *)m->c;\n    pt = (double *)m->ct;\n")),
    "r5": (_INL, _CUR.replace(INIT, "    m = DctVersion();\n    pt = m->ct[0];\n    pc = m->c[0];\n")),
    "r6": (_INL, _CUR.replace(INIT, "    m = DctVersion();\n    pc = *m->c;\n    pt = *m->ct;\n")),
    "r7": (_INL, _CUR.replace(INIT, "    m = DctVersion();\n    pc = m->c[0] + 0;\n    pt = m->ct[0] + 0;\n")),
    "r8": (_inl("double (*)[8]", "m->c"), _CUR.replace(INIT, "    pc = DctVersion()[0];\n    pt = pc + 64;\n")),
    "r9": (_INL, _CUR.replace(INIT, "    m = DctVersion();\n    pc = m->c[0];\n    pt = pc + 64;\n")),
}
REPL = {}
for _k2, (_a, _b) in V.items():
    for _p in [("opt_propagation",), (), ("opt_propagation", "opt_common_subs"), ("opt_propagation", "opt_loop_invariants"),
               ("opt_propagation", "opt_lifetimes"), ("opt_propagation", "opt_dead_assignments")]:
        REPL["%s_%s" % (_k2, "+".join(_p) or "none")] = [(_OLD, _a + _fn(_b, _p))]
SCORE = ["fn_803D2AF8"]

# Pooled .bss: the matrix defined ahead of its users, pool_data on around fn_803D2AF8.
_DEFEND = "const char *lbl_805C4A88;\nDctMatrix lbl_805C4680;\n"
assert _DEFEND in _SRC
_EXT = "extern DctMatrix lbl_805C4680;\n"
_PRE = "#pragma opt_propagation off\nvoid fn_803D2AF8(void) {"
for _nm, _def in [("pool_s", "static DctMatrix lbl_805C4680;\n"), ("pool_g", "DctMatrix lbl_805C4680;\n")]:
    for _pp in ["prop", "noprop"]:
        _body = [(_DEFEND, "const char *lbl_805C4A88;\n"), (_EXT, _def)]
        if _pp == "noprop":
            _body += [("#pragma opt_propagation off\nvoid fn_803D2AF8", "void fn_803D2AF8"), ("    }\n}\n#pragma opt_propagation reset\n", "    }\n}\n")]
        REPL[_nm + "_" + _pp] = _body
        REPL[_nm + "_" + _pp + "_on"] = _body + [("#pragma opt_propagation off\nvoid fn_803D2AF8", "#pragma pool_data on\n#pragma opt_propagation off\nvoid fn_803D2AF8") if _pp == "prop" else ("void fn_803D2AF8(void) {", "#pragma pool_data on\nvoid fn_803D2AF8(void) {")]

_GB = _CUR.replace(INIT, "    lbl_805C4680.version = fn_803D2BF8();\n    pc = lbl_805C4680.c[0];\n    pt = lbl_805C4680.ct[0];\n")
_GB2 = _CUR.replace(INIT, "    m = &lbl_805C4680;\n    m->version = fn_803D2BF8();\n    pc = m->c[0];\n    pt = m->ct[0];\n")
for _nm, _def in [("g_s", "static DctMatrix lbl_805C4680;\n"), ("g_g", "DctMatrix lbl_805C4680;\n"), ("g_x", _EXT)]:
    for _bn, _bb in [("a", _GB), ("b", _GB2)]:
        for _p in [(), ("opt_propagation",)]:
            for _pd in ["", "on"]:
                _r = [(_OLD, _INL + ("#pragma pool_data on\n" if _pd else "") + _fn(_bb, _p) + ("#pragma pool_data reset\n" if _pd else ""))]
                if _def != _EXT:
                    _r = [(_DEFEND, "const char *lbl_805C4A88;\n"), (_EXT, _def)] + _r
                REPL["%s_%s_%s_%s" % (_nm, _bn, "+".join(_p) or "none", _pd or "x")] = _r

_SEP = _CUR.replace(INIT, "    dct_version = fn_803D2BF8();\n    pc = dct_c[0];\n    pt = dct_ct[0];\n").replace("    DctMatrix *m;\n", "")
for _nm, _def in [("s3", "static double dct_c[8][8];\nstatic double dct_ct[8][8];\nstatic const char *dct_version;\n"),
                  ("g3", "double dct_c[8][8];\ndouble dct_ct[8][8];\nconst char *dct_version;\n"),
                  ("z3", "static double dct_c[8][8] = {0};\nstatic double dct_ct[8][8] = {0};\nstatic const char *dct_version = 0;\n")]:
    for _p in [(), ("opt_propagation",)]:
        for _pd in ["", "on"]:
            _r = [(_OLD, _INL + _def + ("#pragma pool_data on\n" if _pd else "") + _fn(_SEP, _p) + ("#pragma pool_data reset\n" if _pd else ""))]
            REPL["%s_%s_%s" % (_nm, "+".join(_p) or "none", _pd or "x")] = _r

import itertools as _it
_D = {"c": "double dct_c[8][8];\n", "t": "double dct_ct[8][8];\n", "v": "const char *dct_version;\n"}
for _perm in _it.permutations("ctv"):
    _def = "".join(_D[x] for x in _perm)
    REPL["perm_" + "".join(_perm)] = [(_OLD, _INL + _def + "#pragma pool_data on\n" + _fn(_SEP, ()) + "#pragma pool_data reset\n")]

_AD0 = "    fn_803D281C(in, out, lbl_805C4680.c);\n"
assert _AD0 in _SRC
_DEF3 = "double dct_c[8][8];\ndouble dct_ct[8][8];\nconst char *dct_version;\n"
_STAND = "void dct_order(double *p, double *q, const char *v) {\n    dct_c[0][0] = *p;\n    dct_ct[0][0] = *q;\n    dct_version = v;\n}\n"
_SEP2 = _CUR.replace(INIT, "    pc = dct_c[0];\n    pt = dct_ct[0];\n    dct_version = fn_803D2BF8();\n").replace("    DctMatrix *m;\n", "")
REPL["ad0"] = [(_AD0, "    fn_803D281C(in, out, dct_c);\n"), ("extern DctMatrix lbl_805C4680;\n", "extern DctMatrix lbl_805C4680;\n" + _DEF3), (_OLD, _INL + "#pragma pool_data on\n" + _fn(_SEP, ()) + "#pragma pool_data reset\n")]
REPL["ad0_ord"] = REPL["ad0"][:2] + [(_OLD, _INL + "#pragma pool_data on\n" + _fn(_SEP2, ()) + "#pragma pool_data reset\n")]
REPL["stand"] = [("extern DctMatrix lbl_805C4680;\n", "extern DctMatrix lbl_805C4680;\n" + _DEF3 + _STAND), (_OLD, _INL + "#pragma pool_data on\n" + _fn(_SEP, ()) + "#pragma pool_data reset\n")]
REPL["stand_pool"] = [("extern DctMatrix lbl_805C4680;\n", "extern DctMatrix lbl_805C4680;\n" + _DEF3 + "#pragma pool_data on\n" + _STAND + "#pragma pool_data reset\n"), (_OLD, _INL + "#pragma pool_data on\n" + _fn(_SEP, ()) + "#pragma pool_data reset\n")]

_INLV = "static inline void DctVersion(void) {\n    dct_version = fn_803D2BF8();\n}\n\n"
_SEP3 = _CUR.replace(INIT, "    DctVersion();\n    pc = dct_c[0];\n    pt = dct_ct[0];\n").replace("    DctMatrix *m;\n", "")
for _p in [(), ("opt_propagation",)]:
    REPL["inlv_" + ("+".join(_p) or "none")] = [("extern DctMatrix lbl_805C4680;\n", "extern DctMatrix lbl_805C4680;\n" + _DEF3), (_OLD, "const char *fn_803D2BF8(void);\n" + _INLV + "#pragma pool_data on\n" + _fn(_SEP3, _p) + "#pragma pool_data reset\n")]

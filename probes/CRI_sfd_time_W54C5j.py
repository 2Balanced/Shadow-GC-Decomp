SCORE = ["fn_803FC728"]
D = """    f32 tol;
    f32 fn;
    f32 ft;
    s32 rate;
    s32 cnt;
    s32 lim;
    s32 res;
    s32 base;
    s32 k;
    SfdLib *lib;

    if (hn->flag[14] != 0) {
        return 1;
    }
    lib = &lbl_805CABA8;"""
names = ["rate", "cnt", "lim", "res", "base", "k"]
REPL = {"base": []}
HD = "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit) {\n"
CALL = "    return HnFrameDue(hn, frm->t, frm->unit);\n"
for i in range(len(names) + 1):
    order = [n for n in names if n != "base"]
    order.insert(i, "base")
    dec = "    f32 tol;\n    f32 fn;\n    f32 ft;\n" + "".join("    s32 %s;\n" % n for n in order) + "    SfdLib *lib;\n"
    REPL["b%d" % i] = [(D, D.replace(D[:D.index("\n    if (hn->flag[14]")], dec.rstrip("\n")))]
REPL["p1"] = [(HD, "static inline s32 HnFrameDue(SfdHn *hn, s32 unit, s32 t) {\n"), (CALL, "    return HnFrameDue(hn, frm->unit, frm->t);\n")]
REPL["p2"] = [(HD, "static inline s32 HnFrameDue(SfdHn *hn, s32 t, const s32 unit) {\n")]
REPL["p3"] = [(HD, "static inline s32 HnFrameDue(SfdHn *hn, const s32 t, s32 unit) {\n")]
REPL["p4"] = [(HD, "static inline s32 HnFrameDue(s32 t, s32 unit, SfdHn *hn) {\n"), (CALL, "    return HnFrameDue(frm->t, frm->unit, hn);\n")]
REPL["p5"] = [(HD, "static inline s32 HnFrameDue(s32 unit, s32 t, SfdHn *hn) {\n"), (CALL, "    return HnFrameDue(frm->unit, frm->t, hn);\n")]
REPL["pb"] = [(HD, "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase) {\n"), ("    s32 base;\n    s32 k;\n    SfdLib *lib;\n\n    if (hn->flag[14]", "    s32 k;\n    SfdLib *lib;\n\n    if (hn->flag[14]"),
              (CALL, "    return HnFrameDue(hn, frm->t, frm->unit, &base);\n"), ("s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n", "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n    s32 base;\n")]
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "sfd_time.c"), "rb").read().decode().replace("\r\n", "\n")
_i = _src.index(HD)
_j = _src.index("\n}\n", _i) + 3
_old = _src[_i:_j]
import re as _re
_new = "static inline s32 HnFrameDue(SfdHn *hn, s32 t, s32 unit, s32 *pbase) {" + _re.sub(r"\bbase\b", "(*pbase)", _old.split("{", 1)[1]).replace("    s32 (*pbase);\n", "")
REPL["pb"] = [(_old, _new), (CALL, "    return HnFrameDue(hn, frm->t, frm->unit, &base);\n"), ("s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n", "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n    s32 base;\n")]
F7 = "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n    if (frm == NULL) {\n        return 0;\n    }\n    return HnFrameDue(hn, frm->t, frm->unit);\n}\n"
for nm, dec in (("tu", "    s32 t;\n    s32 unit;\n"), ("ut", "    s32 unit;\n    s32 t;\n")):
    for asg, a in (("a", "    t = frm->t;\n    unit = frm->unit;\n"), ("b", "    unit = frm->unit;\n    t = frm->t;\n")):
        body = "s32 fn_803FC728(SfdHn *hn, SfdTimeFrm *frm) {\n" + dec + "    if (frm == NULL) {\n        return 0;\n    }\n" + a + "    return HnFrameDue(hn, t, unit);\n}\n"
        REPL["l" + nm + asg] = [(F7, body)]
        REPL["l" + nm + asg + "P"] = [(F7, "#pragma opt_propagation off\n" + body + "#pragma opt_propagation reset\n")]
        REPL["l" + nm + asg + "PL"] = [(F7, "#pragma opt_propagation off\n#pragma opt_lifetimes off\n" + body + "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")]

import itertools
SCORE = ["fn_803EFA14", "fn_803EF8B8"]
CL = """    out->c1.data = NULL;
    out->c1.len = 0;
    out->c2.data = NULL;
    out->c2.len = 0;
    out->x10 = 0;
    out->x14 = 0;
    out->x18 = 0;
"""
INL = """static inline void SfdSjInfoClear(SfdSjInfo *out) {
    out->c1.data = NULL;
    out->c1.len = 0;
    out->c2.data = NULL;
    out->c2.len = 0;
    out->x10 = 0;
    out->x14 = 0;
    out->x18 = 0;
}

"""
INLZ = """static inline void SfdSjInfoClear(SfdSjInfo *out) {
    s32 z = 0;
    out->c1.data = NULL;
    out->c1.len = z;
    out->c2.data = NULL;
    out->c2.len = z;
    out->x10 = z;
    out->x14 = z;
    out->x18 = z;
}

"""
A = "s32 fn_803EFA14(SfdSjHn *hn, s32 i, SfdSjInfo *out) {\n"
B = "s32 fn_803EF8B8(SfdSjHn *hn, s32 i, SfdSjInfo *out) {\n"
NEXT = "static inline void SfdSjGetAll("
REPL = {"base": []}
REPL["i"] = [(NEXT, INL + NEXT), (CL, "    SfdSjInfoClear(out);\n"), (CL, "    SfdSjInfoClear(out);\n")]
REPL["iz"] = [(NEXT, INLZ + NEXT), (CL, "    SfdSjInfoClear(out);\n"), (CL, "    SfdSjInfoClear(out);\n")]
def sc(ps):
    return [(A, "".join("#pragma %s off\n" % p for p in ps) + A)]
for pn, ps in (("p", ["opt_propagation"]), ("l", ["opt_lifetimes"]), ("pl", ["opt_propagation", "opt_lifetimes"]), ("c", ["opt_common_subs"])):
    REPL["P" + pn] = sc(ps)
    REPL["i" + pn] = REPL["i"] + sc(ps)
    REPL["iz" + pn] = REPL["iz"] + sc(ps)
REPL["izpr"] = REPL["iz"] + sc(["opt_propagation"]) + [("s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n", "s32 fn_803EF790(SfdSjHn *hn, s32 i, s32 n) {\n")]

"""Wave 51 (M1): fn_8041DBD4, the shape of the NULL-matrix wrappers' bodies."""
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read().splitlines()
FN = {"Z": "fn_8040B80C", "Y": "fn_8040B848", "X": "fn_8040B884"}
TOP = "&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]"
CV = "6.2831855f * (s32)(u16)(a) / 65536.0f"
def old(ax):
    return [l for l in SRC if l.startswith("inline void Rot%sM(" % ax)][0]
def oldu():
    return [l for l in SRC if l.startswith("inline void UnitM(")][0]
WB = {
    "local": "Mtx34f *p = m; if (!p) { p = %s; } %s(p, %s);",
    "flocal": "float r; if (!m) { m = %s; } r = %s; %s(m, r);",
    "flocal2": "float r = %s; if (!m) { m = %s; } %s(m, r);",
    "cond": "%s(m ? m : %s, %s);",
    "ifelse": "if (m) { %s(m, %s); } else { %s(%s, %s); }",
    "eq": "if (m == 0) { m = %s; } %s(m, %s);",
}
def body(k, ax):
    f = FN[ax]
    if k == "local": return WB[k] % (TOP, f, CV)
    if k == "flocal": return WB[k] % (TOP, CV, f)
    if k == "flocal2": return WB[k] % (CV, TOP, f)
    if k == "cond": return WB[k] % (f, TOP, CV)
    if k == "ifelse": return WB[k] % (f, CV, f, TOP, CV)
    if k == "eq": return WB[k] % (TOP, f, CV)
REPL = {}
for k in WB:
    REPL[k] = [(old(ax), "inline void Rot%sM(Mtx34f *m, int a) { %s }" % (ax, body(k, ax))) for ax in "ZYX"]
UB = {"u_local": "Mtx34f *p = m; if (!p) { p = %s; } fn_8040B6F8(p);" % TOP,
      "u_cond": "fn_8040B6F8(m ? m : %s);" % TOP,
      "u_plain": "fn_8040B6F8(%s);" % TOP}
for k, b in UB.items():
    REPL[k] = [(oldu(), "inline void UnitM(Mtx34f *m) { %s }" % b)]
    REPL[k + "+local"] = REPL[k] + REPL["local"]
SCORE = ["fn_8041DBD4"]

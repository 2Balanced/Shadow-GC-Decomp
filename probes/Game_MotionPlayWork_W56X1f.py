"""Wave 56 (X1): fn_8041DBD4: &s_done as a declared pointer, the clearing loop as an expanded
inline, the m loop's flags through locals."""
SCORE = ["fn_8041DBD4"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_8041DBD4(void *data) {')
e = SRC.index("\n}\n", a) + 3
FN = SRC[a:e]
ANCH = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */"
def fnrep(pairs, f=None):
    f = FN if f is None else f
    for o, n in pairs:
        assert o in f, o[:70]
        f = f.replace(o, n, 1)
    return f
CALL = "    fn_8040C204(lbl_805F13A8);\n    do {\n"
CHK = "            if (s_done[index] != 0) {\n                continue;\n            }\n            k = index * 2;"
SET = "            s_done[index] = 1;\n            parent = list->m_parents[index];"
DECLS = ["    int m;\n", "    int again;\n", "    void **entries = (void **)args->m_entries;\n", "    MotionLayerList *list = args->m_list;\n",
         "    MotionNodeWorld *target = args->m_target;\n", "    int y;\n", "    Mtx34f *dst;\n", "    int x;\n", "    int index;\n", "    int z;\n",
         "    Mtx34f *src;\n", "    int k;\n", "    Mtx34f matrix;\n", "    Mtx34f result;\n", "    int i;\n", "    int c;\n", "    int ii;\n", "    int j;\n",
         "    int other;\n", "    int parent;\n", "    Vec3f *angles;\n"]
REPL = {"base": []}
for slot in range(0, len(DECLS) + 1):
    if slot == 0:
        anc = (DECLS[0], "    s32 *done;\n" + DECLS[0])
    else:
        anc = (DECLS[slot - 1], DECLS[slot - 1] + "    s32 *done;\n")
    REPL["done_s%02d" % slot] = [(FN, fnrep([anc, (CALL, "    fn_8040C204(lbl_805F13A8);\n    done = s_done;\n    do {\n"),
        (CHK, CHK.replace("s_done[index]", "done[index]")), (SET, SET.replace("s_done[index]", "done[index]"))]))]
CB0 = FN.index("    for (c = 0; c < list->m_count; c++) {")
CB1 = FN.index("    fn_8040C204(lbl_805F13A8);\n    do {")
CLRB = FN[CB0:CB1]
CLR_INL = "inline void ClearListFlags(MotionLayerList *list) {\n    int c;\n    int ii;\n\n" + CLRB + "}\n"
REPL["clr_inl"] = [(FN, fnrep([(CLRB, "    ClearListFlags(list);\n"), ("    int c;\n    int ii;\n", "")])), (ANCH, CLR_INL + ANCH)]
CLR_INL2 = "inline void ClearListFlags(MotionLayerList *list) {\n    int ii;\n    int c;\n\n" + CLRB + "}\n"
REPL["clr_inl2"] = [(FN, fnrep([(CLRB, "    ClearListFlags(list);\n"), ("    int c;\n    int ii;\n", "")])), (ANCH, CLR_INL2 + ANCH)]
REPL = {}
RZ = "ROTATE_ZYX(x, y, z);"
assert FN.count(RZ) == 2
def rz(new, pre, which=(0, 1)):
    f = FN
    parts = f.split(RZ)
    out = parts[0]
    for n in range(2):
        out += (new if n in which else RZ) + parts[n + 1]
    return [(FN, out), (ANCH, pre + ANCH)]
ANG = "inline float Angle(s32 v) {\n    return 6.2831855f * (s32)(u16)v / 65536.0f;\n}\n"
M_ANG = ("#define ROT2(FN, v) { Mtx34f *m = TopMatrix(); FN(m, Angle(v)); }\n"
         "#define ROTZYX2(x, y, z) if (z) { ROT2(fn_8040B80C, z); } if (y) { ROT2(fn_8040B848, y); } if (x) { ROT2(fn_8040B884, x); }\n")
M_LOC = ("#define ROT3(FN, v) { Mtx34f *m = TopMatrix(); int a = v; FN(m, 6.2831855f * (s32)(u16)(a) / 65536.0f); }\n"
         "#define ROTZYX3(x, y, z) if (z) { ROT3(fn_8040B80C, z); } if (y) { ROT3(fn_8040B848, y); } if (x) { ROT3(fn_8040B884, x); }\n")
RFN = ("inline void RotZ(s32 v) {\n    Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top];\n    fn_8040B80C(m, 6.2831855f * (s32)(u16)v / 65536.0f);\n}\n"
       "inline void RotY(s32 v) {\n    Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top];\n    fn_8040B848(m, 6.2831855f * (s32)(u16)v / 65536.0f);\n}\n"
       "inline void RotX(s32 v) {\n    Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top];\n    fn_8040B884(m, 6.2831855f * (s32)(u16)v / 65536.0f);\n}\n")
RFN_ZYX = "if (z) { RotZ(z); } if (y) { RotY(y); } if (x) { RotX(x); }"
RZYX_FN = ("inline void RotateZYX(s32 x, s32 y, s32 z) {\n    if (z) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B80C(m, 6.2831855f * (s32)(u16)z / 65536.0f); }\n"
           "    if (y) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B848(m, 6.2831855f * (s32)(u16)y / 65536.0f); }\n"
           "    if (x) { Mtx34f *m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; fn_8040B884(m, 6.2831855f * (s32)(u16)x / 65536.0f); }\n}\n")
for wn, wh in (("both", (0, 1)), ("p", (0,)), ("e", (1,))):
    REPL["ang_" + wn] = rz("ROTZYX2(x, y, z);", ANG + M_ANG, wh)
    REPL["loc_" + wn] = rz("ROTZYX3(x, y, z);", M_LOC, wh)
    REPL["rfn_" + wn] = rz(RFN_ZYX, RFN, wh)
    REPL["rzyx_" + wn] = rz("RotateZYX(x, y, z);", RZYX_FN, wh)
REPL = {}
import itertools as _it
MC = ("#define ROTC(FN, v) { Mtx34f *m = TopMatrix(); Mtx34f *mm = m; FN(mm, 6.2831855f * (s32)(u16)(v) / 65536.0f); }\n")
def rzyx_sel(bits):
    axes = [("z", "fn_8040B80C"), ("y", "fn_8040B848"), ("x", "fn_8040B884")]
    s = ""
    for (v, fn), b in zip(axes, bits):
        s += "if (%s) { %s(%s, %s); } " % (v, "ROTC" if b else "ROT", fn, v)
    return s.strip()
for bits in _it.product((0, 1), repeat=6):
    if not any(bits): continue
    f = FN
    parts = f.split(RZ)
    out = parts[0] + rzyx_sel(bits[:3]) + parts[1] + rzyx_sel(bits[3:]) + parts[2]
    REPL["mc_" + "".join(map(str, bits))] = [(FN, out), (ANCH, MC + ANCH)]
REPL = {}
MC2 = ("inline Mtx34f *Keep(Mtx34f *p) {\n    return p;\n}\n"
       "#define ROTC(FN, v) { Mtx34f *m = Keep(TopMatrix()); FN(m, 6.2831855f * (s32)(u16)(v) / 65536.0f); }\n")
for bits in _it.product((0, 1), repeat=6):
    if not any(bits): continue
    f = FN
    parts = f.split(RZ)
    out = parts[0] + rzyx_sel(bits[:3]) + parts[1] + rzyx_sel(bits[3:]) + parts[2]
    REPL["mk_" + "".join(map(str, bits))] = [(FN, out), (ANCH, MC2 + ANCH)]

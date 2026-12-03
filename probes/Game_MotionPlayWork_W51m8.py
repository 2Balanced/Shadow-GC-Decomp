"""Wave 51 (M1): fn_8041DBD4 (with UnitM + StackTop): the per-axis rotation's own shape."""
R = "if (z) { RotZM(0, z); } if (y) { RotYM(0, y); } if (x) { RotXM(0, x); }"
A1 = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */\n"
CV = "6.2831855f * (s32)(u16)(v) / 65536.0f"
FORMS = {
    "r0": "{ Mtx34f *m = TopMatrix(); FN(m, %s); }" % CV,
    "r1": "{ FN(TopMatrix(), %s); }" % CV,
    "r2": "{ float a = %s; FN(TopMatrix(), a); }" % CV,
    "r3": "{ Mtx34f *m = TopMatrix(); float a = %s; FN(m, a); }" % CV,
    "r4": "{ Mtx34f *m = TopMatrix(); s32 a = (u16)(v); FN(m, 6.2831855f * a / 65536.0f); }",
    "r5": "{ float a = %s; Mtx34f *m = TopMatrix(); FN(m, a); }" % CV,
    "r6": "{ Mtx34f *m; m = TopMatrix(); FN(m, %s); }" % CV,
    "r7": "{ Mtx34f *m = StackTopM(); FN(m, %s); }" % CV,
}
XT = "inline Mtx34f *StackTopM() { return &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; }\n"
REPL = {}
for k, f in FORMS.items():
    mac = "#define ROT2(FN, v) %s\n#define RZYX2(x, y, z) if (z) ROT2(fn_8040B80C, z) if (y) ROT2(fn_8040B848, y) if (x) ROT2(fn_8040B884, x)\n" % f
    REPL[k] = [(A1, XT + mac + A1), (R, "RZYX2(x, y, z)"), (R, "RZYX2(x, y, z)")]
SCORE = ["fn_8041DBD4"]

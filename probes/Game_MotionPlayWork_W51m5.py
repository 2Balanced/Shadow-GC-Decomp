"""Wave 51 (M1): fn_8041DBD4 with the NULL-matrix wrappers: the angle parameter's type and the
conversion spelled inside them (x wants about 3 more neighbours, z one)."""
def rot(t, conv):
    out = []
    for ax in "ZYX":
        old = [l for l in open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read().splitlines() if l.startswith("inline void Rot%sM(" % ax)][0]
        fn = {"Z": "fn_8040B80C", "Y": "fn_8040B848", "X": "fn_8040B884"}[ax]
        new = "inline void Rot%sM(Mtx34f *m, %s a) { if (!m) { m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]; } %s(m, %s); }" % (ax, t, fn, conv)
        out.append((old, new))
    return out
C0 = "6.2831855f * (s32)(u16)(a) / 65536.0f"
C1 = "6.2831855f * (float)(u16)(a) / 65536.0f"
C2 = "(s32)(u16)(a) * 6.2831855f / 65536.0f"
C3 = "6.2831855f * (s32)(a & 0xFFFF) / 65536.0f"
REPL = {}
for t in ("int", "s32", "u32", "u16", "s16", "long", "unsigned short"):
    for cn, c in (("c0", C0), ("c1", C1), ("c2", C2), ("c3", C3)):
        REPL["%s_%s" % (t.replace(" ", ""), cn)] = rot(t, c)
SCORE = ["fn_8041DBD4"]

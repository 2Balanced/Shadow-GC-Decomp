"""Wave 51 (M1): fn_8041DBD4 (UnitM + StackTop): more coalesced copies at other calls."""
A1 = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */\n"
H = """inline void PushS(MotionMatrixStack *s) { fn_8040C204(s); }
inline void PopS(MotionMatrixStack *s) { fn_8040C244(s); }
inline void CopyM(Mtx34f *d, Mtx34f *s) { fn_8040C148(d, s); }
inline Mtx34f *TargetM(MotionNodeWorld *t) { return &t->m_matrix; }
"""
P1 = "        s_rootSet[index] = 0;\n    }\n    fn_8040C204(lbl_805F13A8);\n    do {\n        for (i = 0, again = 0; i < list->m_count; i++) {"
P1n = P1.replace("fn_8040C204(lbl_805F13A8);", "PushS(lbl_805F13A8);")
E = "    } while (again);\n    fn_8040C244(lbl_805F13A8);\n    fn_8040BAC4(TopMatrix(), &result);\n}\n\n/* Blended scale channel: blends"
En = E.replace("fn_8040C244(lbl_805F13A8);", "PopS(lbl_805F13A8);")
C = "                fn_8040C148(dst, src);\n            }\n        }\n    } while (again);\n    fn_8040C244(lbl_805F13A8);\n    fn_8040BAC4(TopMatrix(), &result);"
Cn = C.replace("fn_8040C148(dst, src);", "CopyM(dst, src);")
T = "                    fn_8041116C(dst, &target->m_matrix);\n                }\n                fn_8042062C(dst, src, dst"
Tn = T.replace("&target->m_matrix", "TargetM(target)")
B = (A1, H + A1)
REPL = {
    "push": [B, (P1, P1n)],
    "pop": [B, (E, En)],
    "copy": [B, (C, Cn)],
    "tgt": [B, (T, Tn)],
    "push_pop": [B, (P1, P1n), (E, En)],
    "copy_tgt": [B, (C, Cn), (T, Tn)],
}
SCORE = ["fn_8041DBD4"]

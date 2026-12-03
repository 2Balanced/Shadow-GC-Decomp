"""Wave 51 (M1): fn_8041DBD4 (UnitM + StackTop): NULL-defaulting wrappers at other calls."""
A1 = "/* Blended rotation channel: blends the Euler rotations of the layers as matrices. */\n"
TOP = "&lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]"
H = ("inline void GetN(Mtx34f *d) { fn_8040C148(d, fn_80411700(lbl_805F13A8)); }\n"
     "inline void MulN(Mtx34f *m, Mtx34f *b) { if (!m) { m = %s; } fn_8040BAC4(m, b); }\n"
     "inline void CopyN(Mtx34f *d, Mtx34f *s) { if (!s) { s = %s; } fn_8040C148(d, s); }\n") % (TOP, TOP)
S1 = "fn_8040C148(&s_matrices[index], StackTop());"
S2 = "fn_8040C148(&matrix, StackTop());"
E = "    fn_8040BAC4(TopMatrix(), &result);\n}\n\n/* Blended scale channel: blends"
B = (A1, H + A1)
REPL = {
    "get12": [B, (S1, "GetN(&s_matrices[index]);"), (S2, "GetN(&matrix);")],
    "mul": [B, (E, E.replace("fn_8040BAC4(TopMatrix(), &result)", "MulN(0, &result)"))],
    "copy_sm": [B, ("                fn_8040C148(dst, src);\n            }\n        }\n    } while (again);\n    fn_8040C244(lbl_805F13A8);\n    fn_8040BAC4(TopMatrix(), &result);",
                    "                CopyN(dst, src);\n            }\n        }\n    } while (again);\n    fn_8040C244(lbl_805F13A8);\n    fn_8040BAC4(TopMatrix(), &result);")],
    "unit_dbl": [("inline void UnitM(Mtx34f *m) {", "inline void UnitM(Mtx34f *m) { Mtx34f *t = m; m = t;")],
}
SCORE = ["fn_8041DBD4"]

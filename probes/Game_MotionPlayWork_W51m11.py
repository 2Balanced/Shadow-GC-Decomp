"""Wave 51 (M1): what costs fn_8041DBD4's UnitM two @-numbers."""
U = "                    UnitM(0);\n"
U2 = "                UnitM(0);\n"
D = "inline void UnitM(Mtx34f *m) {\n    if (!m) {\n        m = &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top];\n    }\n    fn_8040B6F8(m);\n}\n"
REPL = {
    "unused": [(U, "                    fn_8040B6F8(TopMatrix());\n"), (U2, "                fn_8040B6F8(TopMatrix());\n")],
    "tern": [(D, "inline void UnitM(Mtx34f *m) {\n    fn_8040B6F8(m ? m : &lbl_805F13A8->m_matrices[lbl_805F13A8->m_top]);\n}\n")],
    "static": [(D, D.replace("inline void", "static inline void"))],
}
SCORE = ["fn_8041DBD4"]

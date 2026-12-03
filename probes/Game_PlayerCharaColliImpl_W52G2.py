"""Wave 52 (G2): fn_80098224 with the lifetime pass off (one value per name) and merged names."""
SCORE = ["fn_80098224"]
DEF = "extern \"C\" UnkCopyVector3_800091EC fn_80098224("
LT = "#pragma opt_lifetimes off\n" + DEF
REPL = {
    "base": [],
    "lt": [(DEF, LT)],
    "lt_obj_touched": [(DEF, LT), ("            void *object = fn_8002735C(hits)->m_object;", "            touched = fn_8002735C(hits)->m_object;\n            void *object = touched;")],
    "lt_touched_top": [(DEF, LT), ("        void *touched;\n", ""), ("    for (int i = 3; i > 0; i--) {", "    void *touched;\n    for (int i = 3; i > 0; i--) {")],
}

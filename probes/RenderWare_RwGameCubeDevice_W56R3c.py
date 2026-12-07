"""Wave 56 (R3): fn_80493C84: a 'complex' constant arm the back end folds (the variable arm is then hoisted)."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
D = "        RwInt32 used;\n"
ARMS = {
    "comma_f": ("", "(format, 2)"),
    "comma_v": ("", "((void)format, 2)"),
    "comma_0": ("", "((void)0, 2)"),
    "or_t": ("        RwInt32 two = 2;\n", "(two | two)"),
    "add_o": ("        RwInt32 one = 1;\n", "(one + one)"),
    "shl_t": ("        RwInt32 two = 2;\n", "(two << 0)"),
    "and_t": ("        RwInt32 two = 2;\n", "(two & two)"),
    "sub_t": ("        RwInt32 two = 2;\n", "(two + two - two)"),
    "neg_t": ("        RwInt32 two = -2;\n", "-two"),
    "not_t": ("        RwInt32 two = ~2;\n", "~two"),
    "deref": ("        RwInt32 two = 2;\n", "*&two"),
}
REPL = {}
for k, (d, a) in ARMS.items():
    REPL[k] = [(D, D + d), (T, "        used = (lbl_805F164C->gx.aa != 0) ? " + a + " : format;\n")]

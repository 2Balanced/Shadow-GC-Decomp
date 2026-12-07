"""Wave 56 (R3): fn_80493C84: a two-instruction constant arm (li + copy) so the variable arm is the hoisted one."""
SCORE = ["fn_80493C84"]
T = "        used = (lbl_805F164C->gx.aa != 0) ? 2 : format;\n"
D = "        RwInt32 used;\n"
FN = "void fn_80493C84(RwDlRenderMode *mode, RwInt32 format) {"
TWO = "static inline RwInt32 Two(void) {\n    return 2;\n}\n\nstatic inline RwInt32 Id(RwInt32 x) {\n    return x;\n}\n\nstatic inline RwInt32 IdL(RwInt32 x) {\n    RwInt32 r = x;\n    return r;\n}\n\n"
ARMS = {
    "asg_comma": ("        RwInt32 two;\n", "(two = 2, two)"),
    "asg": ("        RwInt32 two;\n", "(two = 2)"),
    "asg_comma_f": ("        RwInt32 two;\n", "(two = 2, two + 0)"),
    "inl_two": ("", "Two()"),
    "inl_id": ("", "Id(2)"),
    "inl_idl": ("", "IdL(2)"),
    "asg_used": ("", "(used = 2)"),
}
REPL = {}
for k, (d, a) in ARMS.items():
    REPL[k] = [(FN, TWO + FN), (D, D + d), (T, "        used = (lbl_805F164C->gx.aa != 0) ? " + a + " : format;\n")]

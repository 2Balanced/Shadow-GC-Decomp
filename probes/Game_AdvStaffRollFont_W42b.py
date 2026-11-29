"""Wave 42: ParseEscape - loop-invariant pragmas and escaping digits (retail reloads text[1] per pass)."""
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
F = "const char *Font::ParseEscape(const char *text) {\n"
E = "    return p;\n}\n"
H0 = "static inline u8 ParseHex(const char *text) {\n"
def prag(on, off):
    return [(H0, on + H0), (F + "    const char *p = text + 1;", F + "    const char *p = text + 1;"), ]
REPL = {
  "licm_off_all": [(H0, "#pragma opt_loop_invariants off\n" + H0), (E, E + "#pragma opt_loop_invariants reset\n")],
  "licm_off_fn": [(F, "#pragma opt_loop_invariants off\n" + F), (E, E + "#pragma opt_loop_invariants reset\n")],
  "strength_off_fn": [(F, "#pragma opt_strength_reduction off\n" + F), (E, E + "#pragma opt_strength_reduction reset\n")],
  "cse_off_fn": [(F, "#pragma opt_common_subs off\n" + F), (E, E + "#pragma opt_common_subs reset\n")],
  "licm_off_prop_off": [(F, "#pragma opt_loop_invariants off\n#pragma opt_propagation off\n" + F), (E, E + "#pragma opt_propagation reset\n#pragma opt_loop_invariants reset\n")],
  "dig_ptr": [("    s32 digits[2] = {0, 0};\n    for (int i = 0; i < 2; i++) {\n", "    s32 digits[2] = {0, 0};\n    s32 *d = digits;\n    for (int i = 0; i < 2; i++) {\n"), ("            digits[i] = text[1] - '0';", "            d[i] = text[1] - '0';"), ("            digits[i] = text[1] - 'a' + 10;", "            d[i] = text[1] - 'a' + 10;"), ("            digits[i] = text[1] - 'A' + 10;", "            d[i] = text[1] - 'A' + 10;")],
}

# Wave 51 (agent M8): ParseHex's loop with the digit stored through a pointer that may alias text.
NL = chr(10)
OLD = """    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }
    return digits[0] << 8 | digits[1];"""
BODY = """        if (text[1] >= '0' && text[1] <= '9') {
            *d = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            *d = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            *d = text[1] - 'A' + 10;
        }
"""
V = {
 "dptr": "    s32 digits[2] = {0, 0};\n    for (int i = 0; i < 2; i++) {\n        s32 *d = &digits[i];\n" + BODY + "    }\n    return digits[0] << 8 | digits[1];",
 "dptr_out": "    s32 digits[2] = {0, 0};\n    s32 *d;\n    for (int i = 0; i < 2; i++) {\n        d = digits + i;\n" + BODY + "    }\n    return digits[0] << 8 | digits[1];",
 "dinc": "    s32 digits[2] = {0, 0};\n    s32 *d = digits;\n    for (int i = 0; i < 2; i++, d++) {\n" + BODY + "    }\n    return digits[0] << 8 | digits[1];",
 "charcast": OLD.replace("digits[i] =", "*(s32 *)((char *)digits + i * 4) ="),
 "u8digits": OLD.replace("text[1]", "((const char *)text)[1]").replace("s32 digits[2]", "int digits[2]"),
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
F = "const char *Font::ParseEscape(const char *text) {"
H = "static inline u8 ParseHex(const char *text) {"
for pr in ("optimization_level 3", "optimization_level 2", "optimization_level 1", "opt_unroll_loops off",
           "opt_vectorize_loops off", "optimize_for_size on", "opt_loop_invariants off",
           "opt_common_subs off", "opt_lifetimes off", "opt_dead_code off", "opt_strength_reduction off"):
    k = pr.replace(" ", "_")
    REPL["f_" + k] = [(F, "#pragma " + pr + NL + F)]
    REPL["h_" + k] = [(H, "#pragma " + pr + NL + H)]

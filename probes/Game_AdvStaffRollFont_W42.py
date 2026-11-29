"""Wave 42: ParseEscape - retail reloads text[1] in every pass of ParseHex's loop (GC/2.7 hoists it)."""
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
H0 = """static inline u8 ParseHex(const char *text) {
    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }
    return digits[0] << 8 | digits[1];
}
"""
def body(head, load, tail="    return digits[0] << 8 | digits[1];\n}\n", decl="    s32 digits[2] = {0, 0};\n"):
    return head + decl + "    for (int i = 0; i < 2; i++) {\n" + load + tail
STD = """        if (c >= '0' && c <= '9') {
            digits[i] = c - '0';
        } else if (c >= 'a' && c <= 'f') {
            digits[i] = c - 'a' + 10;
        } else if (c >= 'A' && c <= 'F') {
            digits[i] = c - 'A' + 10;
        }
    }
"""
HD = "static inline u8 ParseHex(const char *text) {\n"
REPL = {
  "vol_ptr": [(H0, body(HD, "        char c = ((const volatile char *)text)[1];\n" + STD))],
  "vol_local": [(H0, body(HD, "        volatile char c = text[1];\n" + STD))],
  "c_local": [(H0, body(HD, "        char c = text[1];\n" + STD))],
  "dig_ptr": [(H0, HD + "    s32 digits[2] = {0, 0};\n    s32 *d = digits;\n    for (int i = 0; i < 2; i++) {\n" + STD.replace("digits[i]", "d[i]") + "    return digits[0] << 8 | digits[1];\n}\n")],
  "dig_char_tbaa": [(H0, HD + "    s32 digits[2] = {0, 0};\n    for (int i = 0; i < 2; i++) {\n        char c = text[1];\n" + STD.replace("digits[i] = ", "*(char *)0 = 0, digits[i] = ") + "    return digits[0] << 8 | digits[1];\n}\n")],
  "nonstatic": [(H0, H0.replace("static inline", "inline"))],
  "u8ret_int": [(H0, H0.replace("static inline u8", "static inline int"))],
  "text_nc": [(H0, H0.replace("const char *text", "char *text")), ("u8 red = ParseHex(p);", "u8 red = ParseHex((char *)p);"), ("ParseHex(p + 2)", "ParseHex((char *)p + 2)"), ("ParseHex(p + 4)", "ParseHex((char *)p + 4)")],
  "c_outside": [(H0, HD + "    s32 digits[2] = {0, 0};\n    char c;\n    for (int i = 0; i < 2; i++) {\n        c = text[1];\n" + STD + "    return digits[0] << 8 | digits[1];\n}\n")],
}

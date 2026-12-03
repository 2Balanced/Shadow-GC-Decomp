# Wave 52 (G4): ParseHex's parameter written to (wave 51 lever: the argument kept as a variable of
# its own), at the top, in the loop and in the loop's step; and the text read through a moved copy.
NL = chr(10)
OLD = """    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {"""
SIG = "static inline u8 ParseHex(const char *text) {"
V = {
 "self_top": [(OLD, "    text = text;" + NL + OLD)],
 "self_loop": [(OLD, OLD + NL + "        text = text;")],
 "self_step": [(OLD, OLD.replace("i++)", "i++, text = text)"))],
 "nc_self_top": [(OLD, "    text = text;" + NL + OLD), (SIG, "static inline u8 ParseHex(char *text) {"), ("ParseHex(p", "ParseHex((char *)p")],
 "pm_top": [(OLD, "    text += 0;" + NL + OLD)],
 "cast_top": [(OLD, "    text = (const char *)text;" + NL + OLD)],
 "cp_loop": [(OLD, OLD + NL + "        const char *t = text;"), ("text[1]", "t[1]")],
}
REPL = V
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]

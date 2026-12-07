# Wave 53 (G3): ParseHex's loop in other forms (while, do-while, goto) and the range tests through
# an inline helper, to keep text[1]'s load in the loop.
NL = chr(10)
OLD = """    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }"""
BODY = """        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
"""
SIG = "static inline u8 ParseHex(const char *text) {"
HLP = ("static inline bool InRange(char c, char lo, char hi) {" + NL + "    return c >= lo && c <= hi;" + NL + "}" + NL + NL)
BODY2 = """        if (InRange(text[1], '0', '9')) {
            digits[i] = text[1] - '0';
        } else if (InRange(text[1], 'a', 'f')) {
            digits[i] = text[1] - 'a' + 10;
        } else if (InRange(text[1], 'A', 'F')) {
            digits[i] = text[1] - 'A' + 10;
        }
"""
REPL = {
 "while": [(OLD, "    int i = 0;" + NL + "    while (i < 2) {" + NL + BODY + "        i++;" + NL + "    }")],
 "dowhile": [(OLD, "    int i = 0;" + NL + "    do {" + NL + BODY + "        i++;" + NL + "    } while (i < 2);")],
 "goto": [(OLD, "    int i = 0;" + NL + "loop:" + NL + BODY + "    if (++i < 2) {" + NL + "        goto loop;" + NL + "    }")],
 "inrange": [(SIG, HLP + SIG), (OLD, "    for (int i = 0; i < 2; i++) {" + NL + BODY2 + "    }")],
 "u32i": [(OLD, OLD.replace("for (int i", "for (u32 i"))],
}
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]

"""Wave 44: ParseEscape.  Retail loads each character once (per pass of ParseHex's loop, and once
in the 'S' case) but sign-extends it again in every statement that tests it, and copies ParseHex's
zeroed digits from a local of the caller."""
SCORE = ["ParseEscape__Q37AdvReal9StaffRoll4FontFPCc"]
PH = """    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }
"""
H = "const char *Font::ParseEscape(const char *text) {\n"
E = "        break;\n    }\n    return p;\n}\n"
def pr(p, v="off", extra=[]):
    return [(H, "#pragma %s %s\n" % (p, v) + H), (E, E + "#pragma %s reset\n" % p)] + extra
def prall(p, v="off"):
    return [("static inline u8 ParseHex(const char *text) {\n", "#pragma %s %s\nstatic inline u8 ParseHex(const char *text) {\n" % (p, v)), (E, E + "#pragma %s reset\n" % p)]
PHC = PH.replace("    for (int i = 0; i < 2; i++) {\n", "    for (int i = 0; i < 2; i++) {\n        char c = text[1];\n").replace("text[1]", "c").replace("char c = c;", "char c = text[1];")
SC = [("        if (*p == '+' || *p == '-') {\n            float sign;\n            if (*p == '+') {", "        char c = *p;\n        if (c == '+' || c == '-') {\n            float sign;\n            if (c == '+') {")]
REPL = {
    "base": [],
    "cse_off": pr("opt_common_subs"),
    "cse_off_all": prall("opt_common_subs"),
    "c_local": [(PH, PHC)],
    "c_local_cse_off_all": [(PH, PHC)] + prall("opt_common_subs"),
    "c_local_S": [(PH, PHC)] + SC,
    "c_local_S_cse_off_all": [(PH, PHC)] + SC + prall("opt_common_subs"),
    "prop_off_all": prall("opt_propagation"),
    "c_local_prop_off_all": [(PH, PHC)] + prall("opt_propagation"),
    "c_local_S_prop_off_all": [(PH, PHC)] + SC + prall("opt_propagation"),
}

PHH = "static inline u8 ParseHex(const char *text) {\n"
NC = (PHH, "static inline u8 ParseHex(char *text) {\n")
CALLS = [("u8 red = ParseHex(p);", "u8 red = ParseHex((char *)p);"), ("u8 green = ParseHex(p + 2);", "u8 green = ParseHex((char *)p + 2);"), ("u8 blue = ParseHex(p + 4);", "u8 blue = ParseHex((char *)p + 4);")]
PV = [("    const char *p = text + 1;\n    switch (*text) {", "    char *p = (char *)text + 1;\n    switch (*text) {")]
REPL.update({
    "nc_helper": [NC] + CALLS,
    "nc_p": [NC] + PV,
    "nc_p_only": PV,
})

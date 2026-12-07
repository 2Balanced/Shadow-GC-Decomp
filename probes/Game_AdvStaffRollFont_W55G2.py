# Wave 55 (G2): fn_803424B0 (parse escape): keeping text[1]'s load inside ParseHex's loop.
# vol_digits (volatile s32 digits[2]): still hoisted, init reordered (92 rows); u32/int digits 98,
# u8 digits 108; counters s16/s8 175, u8 123 (no counted loop, load still hoisted); i<=1, i!=2,
# sizeof, ++i, i declared first: 98. A store to a global inside the loop: still hoisted (98);
# digits as an out parameter (caller arrays): 154.
NL = chr(10)
ARR = "    s32 digits[2] = {0, 0};"
SIG = "static inline u8 ParseHex(const char *text) {"
LOOP = "    for (int i = 0; i < 2; i++) {"
CALLS = [("ParseHex(p)", "ParseHex((char *)p)"), ("ParseHex(p + 2)", "ParseHex((char *)p + 2)"), ("ParseHex(p + 4)", "ParseHex((char *)p + 4)")]
REPL = {
 "base": [],
 "nc": [(SIG, "static inline u8 ParseHex(char *text) {")] + CALLS,
 "nc_gstore": [(SIG, "extern s32 lbl_dummy;" + NL + "static inline u8 ParseHex(char *text) {"), (LOOP, LOOP + NL + "        lbl_dummy = 0;")] + CALLS,
 "nc_cstore": [(SIG, "extern char lbl_dummyc;" + NL + "static inline u8 ParseHex(char *text) {"), (LOOP, LOOP + NL + "        lbl_dummyc = 0;")] + CALLS,
 "nc_tstore": [(SIG, "static inline u8 ParseHex(char *text) {"), (LOOP, LOOP + NL + "        text[3] = 0;")] + CALLS,
 "ncp": [(SIG, "static inline u8 ParseHex(char *text) {"), ("    const char *p = text + 1;", "    char *p = (char *)text + 1;")],
}
HEAD = "    const char *p = text + 1;" + NL + "    switch (*text) {"
REPL["pm1"] = [(HEAD, "    const char *p = text + 1;" + NL + "    switch (p[-1]) {")]
REPL["postinc"] = [(HEAD, "    const char *p = text;" + NL + "    switch (*p++) {")]
REPL["dptr_prop"] = [(ARR, ARR + NL + "    s32 *d = digits;"), ("digits[i] =", "d[i] ="), (SIG, "#pragma opt_propagation off" + NL + SIG), ("    return p;" + NL + "}", "    return p;" + NL + "}" + NL + "#pragma opt_propagation reset")]
END = "    return p;" + NL + "}"
def around(pr):
    return [(SIG, "#pragma %s" % pr + NL + SIG), (END, END + NL + "#pragma reset_dummy")]
REPL["pa_off"] = [(SIG, "#pragma opt_pointer_analysis off" + NL + SIG), (END, END + NL + "#pragma opt_pointer_analysis reset")]
REPL["pa_on"] = [(SIG, "#pragma opt_pointer_analysis on" + NL + SIG), (END, END + NL + "#pragma opt_pointer_analysis reset")]
REPL["intaddr"] = [("digits[i] =", "*(s32 *)((u32)digits + i * 4) =")]
REPL["charaddr"] = [("digits[i] =", "*(s32 *)((char *)digits + i * 4) =")]
REPL["gpstore"] = [(SIG, "extern s32 *lbl_dummyp;" + NL + SIG), (LOOP, LOOP + NL + "        *lbl_dummyp = 0;")]
REPL["gpcstore"] = [(SIG, "extern char *lbl_dummyp;" + NL + SIG), (LOOP, LOOP + NL + "        *lbl_dummyp = 0;")]
BODYHEX = """static inline u8 ParseHex(const char *text) {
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
REPL["hex_after"] = [(BODYHEX, "static inline u8 ParseHex(const char *text);" + NL), (END, END + NL + NL + BODYHEX)]
REPL["hex_after_noproto"] = [(BODYHEX, ""), (END, END + NL + NL + BODYHEX), ("// fn_803424B0: parse escape", "static u8 ParseHex(const char *text);" + NL + "// fn_803424B0: parse escape")]
REPL["nparam"] = [(SIG, "static inline u8 ParseHex(const char *text, int n) {"), (LOOP, "    for (int i = 0; i < n; i++) {"),
                  ("ParseHex(p)", "ParseHex(p, 2)"), ("ParseHex(p + 2)", "ParseHex(p + 2, 2)"), ("ParseHex(p + 4)", "ParseHex(p + 4, 2)")]
REPL["nlocal"] = [(ARR, ARR + NL + "    int n = 2;"), (LOOP, "    for (int i = 0; i < n; i++) {")]
REPL["nconst"] = [(ARR, ARR + NL + "    const int n = 2;"), (LOOP, "    for (int i = 0; i < n; i++) {")]
REPL["nglobal"] = [(SIG, "extern int lbl_dummyn;" + NL + SIG), (LOOP, "    for (int i = 0; i < lbl_dummyn; i++) {")]
REPL["i_from_digits"] = [(LOOP, "    for (int i = digits[0]; i < 2; i++) {")]
REPL["cref"] = [(SIG, "static inline u8 ParseHex(const char *const &text) {")]
REPL["ref"] = [(SIG, "static inline u8 ParseHex(const char *&text) {"), ("ParseHex(p + 2)", "ParseHex(q2)"), ("ParseHex(p + 4)", "ParseHex(q4)"),
               ("        u8 alpha =", "        const char *q2 = p + 2;" + NL + "        const char *q4 = p + 4;" + NL + "        u8 alpha =")]
REPL["charref"] = [(SIG, "static inline u8 ParseHex(const char &c) {" + NL + "    const char *text = &c - 1;"), ("ParseHex(p)", "ParseHex(p[1])"), ("ParseHex(p + 2)", "ParseHex(p[3])"), ("ParseHex(p + 4)", "ParseHex(p[5])")]
SCORE = ["fn_803424B0__Q37AdvReal9StaffRoll4FontFPCc"]

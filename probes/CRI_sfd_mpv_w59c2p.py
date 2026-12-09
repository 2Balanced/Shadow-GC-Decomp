# wave 59 C2: fn_803F770C, kept copies (identity-inline results) live while code is live, to give
# code the three interference neighbours colsim asks for (coordinator's note: dead assignments add
# none). Wraps in combination (w54c2p tried each call alone).
SCORE = ["fn_803F770C"]
A = "s32 fn_803F770C(SfdMpvHn *hn, s32 *len, s32 *pcode, s32 *more) {"
B = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {"
PROP = [(A, "#pragma opt_propagation off\n" + A), (B, "#pragma opt_propagation reset\n" + B)]
WA = [("    if (fn_803F7368(&si, code, q) != 0) {", "    if (SfdMpvResult(fn_803F7368(&si, code, q)) != 0) {")]
WB = [("    switch (fn_803D7224(q)) {\n    case 8:", "    switch (SfdMpvResult(fn_803D7224(q))) {\n    case 8:")]
FB1 = "        pos = fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask));                      \\n"
FB2 = "    pos = fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask));                          \\n"
WC = [(FB1, "        pos = (u8 *)SfdMpvResult((s32)fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask))); \\n")]
WD = [(FB2, "    pos = (u8 *)SfdMpvResult((s32)fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask))); \\n")]
WE = [("    fn_803EF4F4(hn, sj, &q, &r);\n    if (", "    fn_803EF4F4(hn, SfdMpvResult(sj), &q, &r);\n    if (")]
WF = [("            fn_803EF498(hn, sj, pos, r);\n", "            fn_803EF498(hn, SfdMpvResult(sj), pos, r);\n")]
REPL = {"base": [], "prop": PROP,
        "ab": WA + WB, "abc": WA + WB + WC, "abd": WA + WB + WD, "acd": WA + WC + WD, "bcd": WB + WC + WD,
        "abcd": WA + WB + WC + WD, "abe": WA + WB + WE, "abf": WA + WB + WF,
        "ab_p": WA + WB + PROP, "abc_p": WA + WB + WC + PROP, "abcd_p": WA + WB + WC + WD + PROP}

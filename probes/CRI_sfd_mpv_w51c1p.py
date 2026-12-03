SCORE = ["fn_803F4D04"]
OLD = """static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {
    SfdMpvTc *tc = &hn->tm.tcC0;
    if (hn->x3558 < 0) {
        return 0;
    }
    if (hn->tm.tc118.valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {
        return 0;
    }
    return 1;
}"""
BODY = """    if (hn->x3558 < 0) {
        return 0;
    }
    if (t2->valid != 0) {
        return 0;
    }
    if (fn_804021BC(hn->x3558, hn->x355C, tc->x24, tc->x28) != 0) {
        return 0;
    }
    return 1;
}"""
H = "static inline s32 SfdMpvSkipTime(SfdMpvHn *hn) {\n    SfdMpvTc *tc;\n    SfdMpvTc *t2;\n"
V = {}
V["c2"] = H + """    u8 *b = (u8 *)hn;
    tc = (SfdMpvTc *)(b += 0xDF0);
    t2 = (SfdMpvTc *)(b += 0x58);
""" + BODY
V["c5"] = H + """    u8 *b = (u8 *)hn;
    u8 *c = (u8 *)hn;
    tc = (SfdMpvTc *)(b += 0xDF0);
    t2 = (SfdMpvTc *)(c += 0xE48);
""" + BODY
V["c6"] = H + """    u8 *b = (u8 *)hn;
    t2 = (SfdMpvTc *)(b += 0xE48);
    tc = (SfdMpvTc *)(b -= 0x58);
""" + BODY
V["c7"] = H + """    SfdMpvTc *b = &hn->tm.tcC0;
    tc = b++;
    t2 = b++;
""" + BODY
V["c9"] = H + """    u8 *b = (u8 *)hn;
    tc = (SfdMpvTc *)(b += 0xDF0);
    t2 = (SfdMpvTc *)(b += 0x58);
    b += 0;
""" + BODY
REPL = {k: [(OLD, v)] for k, v in V.items()}
for k, txt in {
    "d1": "    SfdMpvTc *b = &hn->tm.tcC0;\n    tc = b++;\n    t2 = ++b;\n",
    "d2": "    SfdMpvTc *b = &hn->tm.tcC0;\n    tc = b;\n    t2 = b += 2;\n",
    "d3": "    SfdMpvTc *b = &hn->tm.tc118;\n    t2 = b;\n    tc = b -= 2;\n",
    "d4": "    SfdMpvTc *b = &hn->tm.tcC0;\n    tc = b++;\n    t2 = b + 1;\n",
    "d5": "    SfdMpvTc *b = &hn->tm.tcC0;\n    tc = b++;\n    b++;\n    t2 = b++;\n",
    "d6": "    SfdMpvTc *b = &hn->tm.tc118;\n    t2 = b--;\n    tc = --b;\n",
}.items():
    REPL[k] = [(OLD, H + txt + BODY)]
for k, txt in {
    "e1": "    SfdMpvTc *b = &hn->tm.tcC0;\n    SfdMpvTc *c = &hn->tm.tc118;\n    tc = b++;\n    t2 = c++;\n",
    "e2": "    SfdMpvTc *b = &hn->tm.tcC0;\n    SfdMpvTc *c = &hn->tm.tc118;\n    t2 = c++;\n    tc = b++;\n",
    "e3": "    SfdMpvTc *c = &hn->tm.tc118;\n    SfdMpvTc *b = &hn->tm.tcC0;\n    tc = b++;\n    t2 = c++;\n",
    "e4": "    SfdMpvTc *b = &hn->tm.tcC0;\n    SfdMpvTc *c = &hn->tm.tc118;\n    tc = b--;\n    t2 = c--;\n",
}.items():
    REPL[k] = [(OLD, H + txt + BODY)]

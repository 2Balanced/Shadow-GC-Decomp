SCORE = ["fn_803F770C"]
REPL = {}
S0 = ("    *len = 0;\n    sj = hn->x1FC8;\n    *pcode = 0;\n    *more = 0;\n    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {", "    sj = hn->x1FC8;\n    *len = 0;\n    *pcode = 0;\n    *more = 0;\n    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {")
B0 = """        if (pos == NULL) {
            n1 = si.c1.len + (si.c2.len - 3);
            *len = (n1 > 0) ? n1 : 0;
        } else {
            *len = SfdMpvOff(&si, pos);
        }
"""
BV = {
 "a": """        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + (si.c2.len - 3);
            *len = (n1 > 0) ? n1 : 0;
        }
""",
 "b": """        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + (si.c2.len - 3);
            *len = (n1 < 0) ? 0 : n1;
        }
""",
 "c": """        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + si.c2.len - 3;
            *len = (n1 < 0) ? 0 : n1;
        }
""",
 "d": """        if (pos != NULL) {
            *len = SfdMpvOff(&si, pos);
        } else {
            n1 = si.c1.len + si.c2.len - 3;
            if (n1 < 0) {
                n1 = 0;
            }
            *len = n1;
        }
""",
}
for k, v in BV.items():
    REPL[k] = [(B0, v)]
    REPL[k + "s"] = [(B0, v), S0]
REPL["s"] = [S0]

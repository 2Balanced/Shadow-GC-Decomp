SCORE = ["fn_803F42F4", "fn_803F7368", "fn_803F770C", "fn_803F6DB8", "fn_803F5F78"]
M_OLD = chr(10).join(open("src/CRI/sfd_mpv.c").read().split(chr(10))[695:702]) + chr(10)
_X = """    for (i = 0; i < lim; i++, p++) {                                                             \
        if ((t = fn_803D7224(p)) & (mask)) {                                                     \
            code = t;                                                                            \
            pos = (si).c1.data + (si).c1.len - n1 + i;                                           \
            goto found;                                                                          \
        }                                                                                        \
    }
"""
F_OLD = """        for (i = 0; i < lim; i++, p++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
"""
def mac(s):
    return "".join(l.ljust(97) + chr(92) + chr(10) for l in s.rstrip(chr(10)).split(chr(10))[:-1]) + s.rstrip(chr(10)).split(chr(10))[-1] + chr(10)
VM = {
"L1": """    for (i = 0; i < lim; i++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
        p++;
    }""",
"L2": """    for (i = 0; i < lim; p++, i++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }""",
"L3": """    i = 0;
    while (i < lim) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
        p++;
        i++;
    }""",
"L4": """    for (i = 0; i < lim; i++) {
        if ((t = fn_803D7224(p++)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }""",
}
VF = {
"L1": """        for (i = 0; i < lim; i++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
            p++;
        }
""",
"L2": """        for (i = 0; i < lim; p++, i++) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
""",
"L3": """        i = 0;
        while (i < lim) {
            if (fn_803D7224(p) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
            p++;
            i++;
        }
""",
"L4": """        for (i = 0; i < lim; i++) {
            if (fn_803D7224(p++) & mask) {
                pos = si.c1.data + si.c1.len - n1 + i;
                goto found;
            }
        }
""",
}
REPL = {k: [(M_OLD, mac(VM[k])), (F_OLD, VF[k])] for k in VM}

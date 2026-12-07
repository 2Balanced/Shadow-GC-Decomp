SCORE = ["fn_803F7368", "fn_803F770C"]
NL = chr(10)
BS = chr(92)
_L = open("src/CRI/sfd_mpv.c").read().split(NL)
_n = [i for i, l in enumerate(_L) if l.startswith("    p = tmp;")][0]
O = NL.join(_L[_n:_n + 8]) + NL


def mac(s):
    L = s.rstrip(NL).split(NL)
    return "".join(l.ljust(97) + BS + NL for l in L[:-1]) + L[-1] + NL


V = {
"pd": """    for (p = tmp; p - tmp < lim; p++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + (p - tmp);
            goto found;
        }
    }
""",
"pd2": """    for (p = tmp; p < tmp + lim; p++) {
        if ((t = fn_803D7224(p)) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + (p - tmp);
            goto found;
        }
    }
""",
"ix": """    for (i = 0; i < lim; i++) {
        if ((t = fn_803D7224(&tmp[i])) & (mask)) {
            code = t;
            pos = (si).c1.data + (si).c1.len - n1 + i;
            goto found;
        }
    }
""",
"blk": """    {
        s32 k;
        p = tmp;
        for (k = 0; k < lim; p++, k++) {
            if ((t = fn_803D7224(p)) & (mask)) {
                code = t;
                pos = (si).c1.data + (si).c1.len - n1 + k;
                goto found;
            }
        }
    }
""",
"blk2": """    {
        u8 *pp = tmp;
        for (i = 0; i < lim; pp++, i++) {
            if ((t = fn_803D7224(pp)) & (mask)) {
                code = t;
                pos = (si).c1.data + (si).c1.len - n1 + i;
                goto found;
            }
        }
    }
""",
"blk3": """    {
        s32 k;
        u8 *pp = tmp;
        for (k = 0; k < lim; pp++, k++) {
            if ((t = fn_803D7224(pp)) & (mask)) {
                code = t;
                pos = (si).c1.data + (si).c1.len - n1 + k;
                goto found;
            }
        }
    }
""",
}
REPL = {"base": []}
for k, v in V.items():
    REPL[k] = [(O, mac(v))]

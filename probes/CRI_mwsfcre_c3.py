SYMBOLS = {"fn_804066B8": "Sint32 fn_804066B8(MwsfdCrePrm *cprm) {"}
HEAD = """
%s
    if (n <= 0) {
        n = 1;
    }
    if (ftype == 2) {
        w60 = 0;
        w5C = 0;
        w58 = 0;
        w48 = 0;
        w4C = 0;
        w64 = n * (rate / 8 / 2048 * 2048);
    } else if (ftype == 3) {
        w60 = 0;
        w58 = 0;
        w48 = 0;
        w4C = 0;
        w64 = n * (rate / 8 / 2048 * 2048);
        w5C = rate / 8 / 2048 * 2048 / 2 + 0x800;
    } else {
        w60 = 0;
        w4C = 0xC1C0;
        w58 = 0x5DCC;
        w48 = 0x5F0C;
        w64 = n * (rate / 8 / 2048 * 2048);
        w5C = rate / 8 / 2048 * 2048 / 2 + 0x800;
    }
    if (lbl_805DD808.n != 0) {
        w54 = 0;
        w50 = 0;
    } else {
        Sint32 fmt = cprm->bufFmt;
        nfrm = cprm->nfrm;
        w = cprm->f08;
        h = cprm->f0C;
        if (fmt >= 4 || fmt < 0) {
            fn_804030F8("E206011: MwsfdCrePrm: illigal buffmt.");
        }
        size = mwsfcre_FrmSize(w, h);
        w50 = nfrm * size;
        w54 = size * 2;
    }
    return w60 + (w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800);
"""
import itertools
names = ["w60", "w5C", "w58", "w48", "w4C", "w64", "w54", "w50", "nfrm", "w", "h", "size"]
orders = {
 "a": ["nfrm","w64","w60","w5C","w58","w48","w4C","h","w","w54","w50","size"],
 "b": ["w64","w60","w5C","w58","w48","w4C","nfrm","h","w","w54","w50","size"],
 "c": ["w60","w5C","w58","w48","w4C","w64","w54","w50","nfrm","w","h","size"],
 "d": ["nfrm","w","h","w64","w60","w5C","w58","w48","w4C","w54","w50","size"],
}

NL = chr(10)
firsts = list(itertools.permutations(["    Sint32 n = cprm->f14;" + NL, "    Sint32 ftype = cprm->ftype;" + NL, "    Sint32 rate = cprm->f04;" + NL]))
BODIES = {"fn_804066B8": {}}
for k, v in orders.items():
    for fi, f in enumerate(firsts):
        BODIES["fn_804066B8"]["%s%d" % (k, fi)] = HEAD % ("".join(f) + "".join("    Sint32 %s;" % x + NL for x in v))
base = BODIES["fn_804066B8"]["a1"]
SUMOLD = "    return w60 + (w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800);"
sums = {
 "s1": "    size = w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800;" + NL + "    return w60 + size;",
 "s2": "    return w60 + (w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800);",
 "s3": "    return w60 + ((((((((((w5C + w58) + 0x20) + w64) + 0x840) + w54) + w50) + w48) + w4C) + 0x4800));",
}
BODIES = {"fn_804066B8": {}}
for k, v in sums.items():
    BODIES["fn_804066B8"][k] = base.replace(SUMOLD, v)
def stm(terms, init="size = %s;", final="    return w60 + size;"):
    out = ["    " + init % terms[0]] + ["    size += %s;" % t for t in terms[1:]] + [final]
    return NL.join(out)
T = ["w5C", "w58", "0x20", "w64", "0x840", "w54", "w50", "w48", "w4C", "0x4800"]
sums = {
 "t1": stm(T),
 "t2": stm(["w5C + w58"] + T[2:]),
 "t3": stm(["w5C + w58 + 0x20"] + T[3:]),
 "t4": stm(["w5C + w58 + 0x20", "w64 + 0x840", "w54", "w50", "w48", "w4C", "0x4800"]),
 "t5": stm(["w5C + w58 + 0x20", "w64 + 0x40 + 0x800", "w54 + w50", "w48 + w4C", "0x4000 + 0x700 + 0x100"]),
 "t6": stm(T, final="    size += w60;" + NL + "    return size;"),
}
BODIES = {"fn_804066B8": {}}
for k, v in sums.items():
    BODIES["fn_804066B8"][k] = base.replace(SUMOLD, v)
sums = {
 "u1": "    return w60 + (w5C + w58 + 0x20u + w64 + 0x840u + w54 + w50 + w48 + w4C + 0x4800u);",
 "u2": "    return w60 + (Sint32)(w5C + w58 + 0x20u + w64 + 0x840u + w54 + w50 + w48 + w4C + 0x4800u);",
 "u3": "    return w5C + w58 + 0x20 + w64 + 0x840 + w54 + w50 + w48 + w4C + 0x4800 + w60;",
 "u4": "    return w60 + (w5C + w58 + sizeof(int[8]) + w64 + sizeof(char[0x840]) + w54 + w50 + w48 + w4C + sizeof(char[0x4800]));",
 "u5": "    return w60 + (w5C + w58 + (Sint32)0x20 + w64 + (Sint32)0x840 + w54 + w50 + w48 + w4C + (Sint32)0x4800);",
 "u6": "    return w60 + (w5C + w58 + 0x20L + w64 + 0x840L + w54 + w50 + w48 + w4C + 0x4800L);",
}
BODIES = {"fn_804066B8": {}}
for k, v in sums.items():
    BODIES["fn_804066B8"][k] = base.replace(SUMOLD, v)

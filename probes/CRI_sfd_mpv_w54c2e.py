import itertools
SCORE = ["fn_803F42F4", "fn_803F7368", "fn_803F770C"]
_L = open("src/CRI/sfd_mpv.c").read().split(chr(10))
M_OLD = chr(10).join(_L[688:702]) + chr(10)
def mac(s):
    ls = s.rstrip(chr(10)).split(chr(10))
    return "".join(l.ljust(97) + chr(92) + chr(10) for l in ls[:-1]) + ls[-1] + chr(10)
DECL = {"i": "s32 i;", "p": "u8 *p;", "lim": "s32 lim;", "n1": "s32 n1;", "n2": "s32 n2;"}
def body(decls, wrap):
    d = "".join("        " + DECL[x] + chr(10) for x in decls)
    core = """n1 = ((si).c1.len < 3) ? (si).c1.len : 3;
n2 = ((si).c2.len < 3) ? (si).c2.len : 3;
memcpy(tmp, (si).c1.data + (si).c1.len - n1, n1);
memcpy(tmp + n1, (si).c2.data, n2);
lim = n1 + n2 - 3;
p = tmp;
for (i = 0; i < lim; p++, i++) {
    if ((t = fn_803D7224(p)) & (mask)) {
        code = t;
        pos = (si).c1.data + (si).c1.len - n1 + i;
        goto found;
    }
}"""
    ind = "        " if wrap else "    "
    core = chr(10).join(ind + l for l in core.split(chr(10)))
    s = "#define SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)" + chr(10)
    if wrap:
        s += "    {" + chr(10) + d + core + chr(10) + "    }" + chr(10)
    else:
        s += core + chr(10)
    return mac(s)
REPL = {"L2": [(M_OLD, body([], False))]}
for k in [("i",), ("i", "p"), ("p", "i"), ("i", "p", "lim"), ("lim", "p", "i"), ("n1", "n2", "lim", "p", "i"), ("i", "p", "lim", "n2", "n1"), ("n1","n2"), ("n2","n1")]:
    REPL["B_" + "_".join(k)] = [(M_OLD, body(k, True))]

SCORE = ["fn_803F42F4", "fn_803F7368", "fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c").read()
_L = _T.split(chr(10))
_s = [i for i, l in enumerate(_L) if l.startswith("#define SFD_MPV_SPLIT(")][0]
_e = _s
while _L[_e].endswith(chr(92)):
    _e += 1
M_OLD = chr(10).join(_L[_s:_e + 1]) + chr(10)
def mac(s):
    ls = s.rstrip(chr(10)).split(chr(10))
    return "".join(l.ljust(97) + chr(92) + chr(10) for l in ls[:-1]) + ls[-1] + chr(10)
NN = {
 "t": ("n1 = ((si).c1.len < 3) ? (si).c1.len : 3;\nn2 = ((si).c2.len < 3) ? (si).c2.len : 3;\n",
       "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"),
 "ie": ("if ((si).c1.len < 3) {\n    n1 = (si).c1.len;\n} else {\n    n1 = 3;\n}\nif ((si).c2.len < 3) {\n    n2 = (si).c2.len;\n} else {\n    n2 = 3;\n}\n",
        "        if (si.c1.len < 3) {\n            n1 = si.c1.len;\n        } else {\n            n1 = 3;\n        }\n        if (si.c2.len < 3) {\n            n2 = si.c2.len;\n        } else {\n            n2 = 3;\n        }\n"),
 "cl": ("n1 = (si).c1.len;\nif (n1 >= 3) {\n    n1 = 3;\n}\nn2 = (si).c2.len;\nif (n2 >= 3) {\n    n2 = 3;\n}\n",
        "        n1 = si.c1.len;\n        if (n1 >= 3) {\n            n1 = 3;\n        }\n        n2 = si.c2.len;\n        if (n2 >= 3) {\n            n2 = 3;\n        }\n"),
}
LOOP = {"a": "i++, p++", "b": "p++, i++"}
def body(nn, lp):
    core = NN[nn][0] + """memcpy(tmp, (si).c1.data + (si).c1.len - n1, n1);
memcpy(tmp + n1, (si).c2.data, n2);
lim = n1 + n2 - 3;
p = tmp;
for (i = 0; i < lim; LOOP) {
    if ((t = fn_803D7224(p)) & (mask)) {
        code = t;
        pos = (si).c1.data + (si).c1.len - n1 + i;
        goto found;
    }
}""".replace("LOOP", LOOP[lp])
    core = chr(10).join("    " + l for l in core.split(chr(10)))
    return mac("#define SFD_MPV_SPLIT(si, mask, tmp, pos, code, t, n1, n2, lim, p, i, found)" + chr(10) + core + chr(10))
F_OLD = "        n1 = (si.c1.len < 3) ? si.c1.len : 3;\n        n2 = (si.c2.len < 3) ? si.c2.len : 3;\n"
L_OLD = "        for (i = 0; i < lim; i++, p++) {\n            if (fn_803D7224(p) & mask) {"
REPL = {}
for nn in NN:
    for lp in LOOP:
        REPL[nn + lp] = [(M_OLD, body(nn, lp)), (F_OLD, NN[nn][1]), (L_OLD, L_OLD.replace("i++, p++", LOOP[lp]))]

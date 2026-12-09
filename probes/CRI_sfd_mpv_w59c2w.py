# wave 59 C2: fn_803F770C with the FINDB wraps kept (93): pos given an earlier web (the c1.data
# argument of FIND1's first call), so FIND1's pos results become later webs and a result wrap there
# can coalesce (the third neighbour of code), FIND1-only macro copy.
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
def mac(name):
    i = _T.index("#define %s(" % name)
    j = _T.index("\nfound:\n", i) + len("\nfound:\n") if "FIND" in name else _T.index("    }\n\n", i) + 6
    return _T[i:j]
S1 = mac("SFD_MPV_SPLIT"); F1M = mac("SFD_MPV_FIND")
ANCH = "#define SFD_MPV_FINDB("
F1 = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"
def fl(m, start):
    return [l for l in m.splitlines(True) if l.startswith(start)][0]
def edit(m, start, old, new):
    l = fl(m, start)
    body = l.rstrip(chr(10)).rstrip().rstrip(chr(92)).rstrip().replace(old, new, 1)
    return m.replace(l, "%-97s" % body + chr(92) + chr(10), 1)
def variant(edits):
    sx = S1.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITX(")
    fx = F1M.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITX(si")
    for e in edits:
        fx = edit(fx, *e)
    return [(ANCH, sx + "\n" + fx + "\n" + ANCH), (F1, F1.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX("))]
PE = ("    pos = fn_803D7038((si).c1.data", "pos = fn_803D7038((si).c1.data,", "pos = (si).c1.data; pos = fn_803D7038(pos,")
W1 = ("    pos = (si).c1.data; pos = fn_803D7038(pos", "fn_803D7038(pos, (si).c1.len, (mask))", "SfdMpvPtr(fn_803D7038(pos, (si).c1.len, (mask)))")
W6 = ("        pos = fn_803D7038((si).c2.data", "fn_803D7038((si).c2.data, (si).c2.len, (mask))", "SfdMpvPtr(fn_803D7038((si).c2.data, (si).c2.len, (mask)))")
REPL = {"x0": variant([]), "pe": variant([PE]), "pe_s1": variant([PE, W1]), "pe_s6": variant([PE, W6]), "pe_s16": variant([PE, W1, W6])}

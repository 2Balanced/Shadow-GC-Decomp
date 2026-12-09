# wave 59 C2: fn_803F770C, identity wrappers (SfdMpvResult / a pointer twin) at each value inside
# FIND1's and FINDB's macro bodies (FIND1/FINDB-only copies of the macros), one site per variant,
# measured with build/t/deg770.py for code's permanent degree (w54c2p wrapped the body's calls).
SCORE = ["fn_803F770C"]
_T = open("src/CRI/sfd_mpv.c", encoding="utf-8").read()
def mac(name):
    i = _T.index("#define %s(" % name)
    j = _T.index("\nfound:\n", i) + len("\nfound:\n") if "FIND" in name else _T.index("    }\n\n", i) + 6
    return _T[i:j]
S1 = mac("SFD_MPV_SPLIT"); F1M = mac("SFD_MPV_FIND"); FBM = mac("SFD_MPV_FINDB")
PTR = "static inline u8 *SfdMpvPtr(u8 *p) {\n    return p;\n}\n\n"
ANCH = "#define SFD_MPV_FINDB("
F1 = "    SFD_MPV_FIND(si, 0xCE, tmp1, pos, code, t, n1, n2, lim, p, i, found1)"
FB = "            SFD_MPV_FINDB(si, 0xCC, tmp2, pos, c, t, n1, n2, lim, p, i, found2)"
def line(m, start):
    return [l for l in m.splitlines(True) if l.startswith(start)]
def wrap_line(l, old, new):
    body = l.rstrip(chr(10)).rstrip().rstrip(chr(92)).rstrip()
    assert old in body, (old, body)
    body = body.replace(old, new, 1)
    return "%-97s" % body + chr(92) + chr(10)
def variant(split_edits=(), find_edits=(), findb_edits=()):
    sx = S1.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITX(")
    for start, old, new in split_edits:
        for l in line(sx, start)[:1]:
            sx = sx.replace(l, wrap_line(l, old, new), 1)
    fx = F1M.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITX(si")
    for k, (start, old, new) in enumerate(find_edits):
        ls = line(fx, start)
        idx = new[1] if isinstance(new, tuple) else 0
        nn = new[0] if isinstance(new, tuple) else new
        l = ls[idx]
        fx = fx.replace(l, wrap_line(l, old, nn), 1) if idx == 0 else fx[:fx.index(l, fx.index(ls[0]) + 1)] + wrap_line(l, old, nn) + fx[fx.index(l, fx.index(ls[0]) + 1) + len(l):]
    sb = S1.replace("SFD_MPV_SPLIT(", "SFD_MPV_SPLITY(")
    bx = FBM.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBX(").replace("SFD_MPV_SPLIT(si", "SFD_MPV_SPLITY(si")
    for start, old, new, where in findb_edits:
        if where == "split":
            for l in line(sb, start)[:1]:
                sb = sb.replace(l, wrap_line(l, old, new), 1)
        else:
            for l in line(bx, start)[:1]:
                bx = bx.replace(l, wrap_line(l, old, new), 1)
    return [(ANCH, PTR + sx + "\n" + fx + "\n" + sb + "\n" + bx + "\n" + ANCH),
            (F1, F1.replace("SFD_MPV_FIND(", "SFD_MPV_FINDX(")),
            (FB, FB.replace("SFD_MPV_FINDB(", "SFD_MPV_FINDBX("))]
R = "SfdMpvResult("
REPL = {"x0": variant()}
REPL["s1"] = variant(find_edits=[("    pos = fn_803D7038((si).c1.data", "fn_803D7038((si).c1.data, (si).c1.len, (mask))", "SfdMpvPtr(fn_803D7038((si).c1.data, (si).c1.len, (mask)))")])
REPL["s2"] = variant(find_edits=[("        code = fn_803D7224(pos);", "fn_803D7224(pos)", R + "fn_803D7224(pos))")])
REPL["s3"] = variant(split_edits=[("        if ((t = fn_803D7224(p))", "fn_803D7224(p)", R + "fn_803D7224(p))")])
REPL["s4"] = variant(split_edits=[("            code = t;", "code = t;", "code = " + R + "t);")])
REPL["s5"] = variant(split_edits=[("            pos = (si).c1.data", "(si).c1.data + (si).c1.len - n1 + i", "SfdMpvPtr((si).c1.data + (si).c1.len - n1 + i)")])
REPL["s6"] = variant(find_edits=[("        pos = fn_803D7038((si).c2.data", "fn_803D7038((si).c2.data, (si).c2.len, (mask))", "SfdMpvPtr(fn_803D7038((si).c2.data, (si).c2.len, (mask)))")])
REPL["s7"] = variant(find_edits=[("            code = fn_803D7224(pos);", "fn_803D7224(pos)", R + "fn_803D7224(pos))")])
REPL["s8"] = variant(split_edits=[("    n1 = ", "((si).c1.len < 3) ? (si).c1.len : 3", R + "((si).c1.len < 3) ? (si).c1.len : 3)")])
REPL["s9"] = variant(split_edits=[("    n2 = ", "((si).c2.len < 3) ? (si).c2.len : 3", R + "((si).c2.len < 3) ? (si).c2.len : 3)")])
REPL["s10"] = variant(split_edits=[("    lim = ", "n2 + n1 - 3", R + "n2 + n1 - 3)")])
REPL["b1"] = variant(findb_edits=[("        pos = fn_803D7124((si).c2.data", "fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask))", "SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)))", "b")])
REPL["b2"] = variant(findb_edits=[("    pos = fn_803D7124((si).c1.data", "fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask))", "SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)))", "b")])
REPL["b3"] = variant(findb_edits=[("    n1 = ", "((si).c1.len < 3) ? (si).c1.len : 3", R + "((si).c1.len < 3) ? (si).c1.len : 3)", "split")])
REPL["b4"] = variant(findb_edits=[("    n2 = ", "((si).c2.len < 3) ? (si).c2.len : 3", R + "((si).c2.len < 3) ? (si).c2.len : 3)", "split")])
REPL["b5"] = variant(findb_edits=[("    lim = ", "n2 + n1 - 3", R + "n2 + n1 - 3)", "split")])
REPL["b6"] = variant(findb_edits=[("            pos = (si).c1.data", "(si).c1.data + (si).c1.len - n1 + i", "SfdMpvPtr((si).c1.data + (si).c1.len - n1 + i)", "split")])
# second round: FINDB's two result wraps (b1, b2: +1 each, rows unchanged) with a third site.
B1 = ("        pos = fn_803D7124((si).c2.data", "fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask))", "SfdMpvPtr(fn_803D7124((si).c2.data + (si).c2.len, (si).c2.len, (mask)))", "b")
B2 = ("    pos = fn_803D7124((si).c1.data", "fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask))", "SfdMpvPtr(fn_803D7124((si).c1.data + (si).c1.len, (si).c1.len, (mask)))", "b")
BB = variant(findb_edits=[B1, B2])
def plus(extra):
    return BB + extra
REPL = {"bb": BB,
        "bb_s3": variant(split_edits=[("        if ((t = fn_803D7224(p))", "fn_803D7224(p)", R + "fn_803D7224(p))")], findb_edits=[B1, B2]),
        "bb_end": plus([("            end = si.c1.data + si.c1.len;\n", "            end = SfdMpvPtr(si.c1.data + si.c1.len);\n"),
                        ("            end = si.c2.data + si.c2.len;\n", "            end = SfdMpvPtr(si.c2.data + si.c2.len);\n")]),
        "bb_q": plus([("            q = pos;\n", "            q = SfdMpvPtr(pos);\n")]),
        "bb_a5": plus([("            fn_803EF498(hn, sj, pos, r);\n", "            fn_803EF498(hn, sj, SfdMpvPtr(pos), r);\n")]),
        "bb_a6": plus([("            fn_803EF498(hn, sj, pos, r);\n", "            fn_803EF498(hn, sj, pos, SfdMpvPtr(r));\n")]),
        "bb_sj": plus([("    fn_803EF4F4(hn, sj, &q, &r);\n", "    fn_803EF4F4(hn, SfdMpvResult(sj), &q, &r);\n")]),
        "bb_cd": plus([("    if (fn_803F7368(&si, code, q) != 0) {", "    if (fn_803F7368(&si, SfdMpvResult(code), q) != 0) {")]),
        "bb_q7": plus([("    if (fn_803F7368(&si, code, q) != 0) {", "    if (fn_803F7368(&si, code, SfdMpvPtr(q)) != 0) {")]),
        "bb_sw": plus([("    switch (fn_803D7224(q)) {", "    switch (fn_803D7224(SfdMpvPtr(q))) {")]),
        "bb_r": plus([("            r = end;\n", "            r = SfdMpvPtr(end);\n")]),
        }
# third round: FIND1's loop counter / cursor as identity-inline results (numbered as inline
# results, after the ChkSpace locals: colsim wanted FIND1's i numbered last).
S3 = ("        if ((t = fn_803D7224(p))", "fn_803D7224(p)", R + "fn_803D7224(p))")
I0 = ("    for (i = 0; i < lim; p++, i++) {", "for (i = 0;", "for (i = " + R + "0);")
P0 = ("    p = tmp;", "p = tmp;", "p = SfdMpvPtr(tmp);")
REPL = {"bb": BB, "bbs3": variant(split_edits=[S3], findb_edits=[B1, B2]),
        "bb_i0": variant(split_edits=[I0], findb_edits=[B1, B2]),
        "bb_p0": variant(split_edits=[P0], findb_edits=[B1, B2]),
        "bb_ip": variant(split_edits=[I0, P0], findb_edits=[B1, B2]),
        "bbs3_i0": variant(split_edits=[S3, I0], findb_edits=[B1, B2]),
        "bbs3_p0": variant(split_edits=[S3, P0], findb_edits=[B1, B2]),
        "bbs3_ip": variant(split_edits=[S3, I0, P0], findb_edits=[B1, B2]),
        "x_i0": variant(split_edits=[I0]),
        }
# fourth round: a third site after *pcode = code (pcode dead there): FINDB's loop value.
B7 = ("        if ((t = fn_803D7224(p))", "fn_803D7224(p)", R + "fn_803D7224(p))", "split")
B8 = ("        code = fn_803D7224(pos);", "fn_803D7224(pos)", R + "fn_803D7224(pos))", "b")
REPL = {"bb_b7": variant(findb_edits=[B1, B2, B7]), "bb_b8": variant(findb_edits=[B1, B2, B8]),
        "bb_b78": variant(findb_edits=[B1, B2, B7, B8])}

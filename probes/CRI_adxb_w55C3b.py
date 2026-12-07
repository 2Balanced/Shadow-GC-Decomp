"""Wave 55 (C3): fn_803BA2C8 with parts of the decode end as expanded inlines (each with its own locals)."""
import itertools
SCORE = ["fn_803BA2C8"]
FDC = """                pd = adxb->adxpd;
                fn_803BC218();
                for (i = 0; i < pd->result * 32; i++) {
                    lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
                }
                fn_803BC1F8();
"""
FDCI = """static inline void adxb_fdc(ADXB adxb) {
    AdxbDecHn *pd;
    s32 i;

    pd = adxb->adxpd;
    fn_803BC218();
    for (i = 0; i < pd->result * 32; i++) {
        lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
    }
    fn_803BC1F8();
}

"""
BODY = """            blk = adxb->f58;
            nch = adxb->f54;
            pos = adxb->f68;
            buf = adxb->f5c;
            len = adxb->f40;
            ofs = adxb->f44;
            t = blk - 1;
            t = adxb->f70 + t;
            pad = (blk - 1) - t % blk;
            nblk = fn_803C3D4C(adxb->adxpd);
            n = nblk * blk / adxb->f50;
            if (t / blk * adxb->f50 <= nblk) {
                n -= pad;
            }
            adxb->f90 = n;
            adxb->f94 = nblk * nch;
            pos += n;
            if (pos >= len) {
                pos -= len;
                if (adxb->f50 == 2 || adxb->fdc != NULL) {
                    adxb_cpy(buf, buf + len, pos);
                    adxb_cpy(buf + ofs, buf + (ofs + len), pos);
                } else {
                    adxb_cpy(buf, buf + len, pos);
                }
            }
"""
def dd(t, k):
    return "".join((l[k:] if l.startswith(" " * k) else l) + "\n" for l in t.rstrip("\n").split("\n"))
DECLS = {
 "o": ["t", "n", "ofs", "nch", "nblk", "buf", "pos", "blk", "pad", "len"],
 "r": ["len", "pad", "blk", "pos", "buf", "nblk", "nch", "ofs", "n", "t"],
 "x": ["blk", "nch", "pos", "buf", "len", "ofs", "t", "pad", "nblk", "n"],
 "y": ["n", "nblk", "pad", "t", "ofs", "len", "buf", "pos", "nch", "blk"],
}
def decl(names):
    return "".join("    %s %s;\n" % ("s16 *" if v == "buf" else "s32", v) for v in names).replace("s16 * buf", "s16 *buf")
FNH = "void fn_803BA2C8(ADXB adxb) {\n"
ODECL = """    s32 t;
    s32 n;
    s32 ofs;
    s32 nch;
    s32 nblk;
    s16 *buf;
    AdxbDecHn *pd;
    s32 pos;
    s32 blk;
    s32 i;
    s32 pad;
    s32 len;
"""
REPL = {}
REPL["fdc"] = [(FDC, "                adxb_fdc(adxb);\n"), (FNH, FDCI + FNH), (ODECL, ODECL.replace("    AdxbDecHn *pd;\n", "").replace("    s32 i;\n", ""))]
for dk, names in DECLS.items():
    ENDI = "static inline void adxb_decend(ADXB adxb) {\n" + decl(names) + "\n" + dd(BODY, 8) + "}\n\n"
    REPL["end" + dk] = [(BODY, "            adxb_decend(adxb);\n"), (FNH, ENDI + FNH), (ODECL, "    AdxbDecHn *pd;\n    s32 i;\n")]
    REPL["both" + dk] = [(BODY, "            adxb_decend(adxb);\n"), (FDC, "                adxb_fdc(adxb);\n"), (FNH, FDCI + ENDI + FNH), (ODECL, "")]
    REPL["both2" + dk] = [(BODY, "            adxb_decend(adxb);\n"), (FDC, "                adxb_fdc(adxb);\n"), (FNH, ENDI + FDCI + FNH), (ODECL, "")]
OT = "    t = blk - 1;\n    t = adxb->f70 + t;\n    pad = (blk - 1) - t % blk;\n"
TS = {"0": OT,
      "a": "    pad = t = blk - 1;\n    t += adxb->f70;\n    pad -= t % blk;\n",
      "b": "    t = blk - 1;\n    pad = t;\n    t += adxb->f70;\n    pad -= t % blk;\n",
      "c": "    t = blk - 1;\n    pad = t;\n    t = adxb->f70 + t;\n    pad -= t % blk;\n",
      "e": "    t = blk - 1;\n    pad = t;\n    t = adxb->f70 + t;\n    pad = pad - t % blk;\n",
      "f": "    t = blk - 1;\n    pad = t - (adxb->f70 + t) % blk;\n    t = adxb->f70 + t;\n",
      "g": "    pad = blk - 1;\n    t = adxb->f70 + pad;\n    pad -= t % blk;\n"}
FD = {"pi": "    AdxbDecHn *pd;\n    s32 i;\n", "ip": "    s32 i;\n    AdxbDecHn *pd;\n"}
ENDX = "static inline void adxb_decend(ADXB adxb) {\n" + decl(DECLS["x"]) + "\n" + dd(BODY, 8) + "}\n\n"
for tk, tv in TS.items():
    for fk, fv in FD.items():
        REPL["x" + tk + fk] = [(BODY, "            adxb_decend(adxb);\n"), (FNH, ENDX.replace(OT, tv) + FNH), (ODECL, fv)]
TS2 = {"h": "    pad = t = blk - 1;\n    t = adxb->f70 + t;\n    pad = pad - t % blk;\n",
       "i": "    n = t = blk - 1;\n    t = adxb->f70 + t;\n    pad = n - t % blk;\n",
       "j": "    t = blk - 1;\n    n = t;\n    t = adxb->f70 + t;\n    pad = n - t % blk;\n",
       "k": "    t = blk - 1;\n    nblk = t;\n    t = adxb->f70 + t;\n    pad = nblk - t % blk;\n",
       "l": "    nblk = t = blk - 1;\n    t = adxb->f70 + t;\n    pad = nblk - t % blk;\n",
       "m": "    n = blk - 1;\n    t = adxb->f70 + n;\n    pad = n - t % blk;\n",
       "o": "    nblk = blk - 1;\n    t = adxb->f70 + nblk;\n    pad = nblk - t % blk;\n"}
for tk, tv in TS2.items():
    REPL["x" + tk + "ip"] = [(BODY, "            adxb_decend(adxb);\n"), (FNH, ENDX.replace(OT, tv) + FNH), (ODECL, FD["ip"])]
FE = "            adxb->stat = 3;\n        }\n    }\n}\n"
ALLT = dict(TS); ALLT.update(TS2)
for pr in ["opt_lifetimes", "opt_propagation", "opt_common_subs"]:
    for tk, tv in ALLT.items():
        for ck, cv in {"": [], "m": [("            if (t / blk * adxb->f50 <= nblk) {\n", "            if (adxb->f50 * (t / blk) <= nblk) {\n")]}.items():
            REPL["P%s_%s%s" % (pr[4:7], tk, ck)] = [(BODY, "            adxb_decend(adxb);\n"), (FNH, ENDX.replace(OT, tv).replace("    if (t / blk * adxb->f50 <= nblk) {\n", "    if (adxb->f50 * (t / blk) <= nblk) {\n" if ck else "    if (t / blk * adxb->f50 <= nblk) {\n") + "#pragma %s off\n" % pr + FNH), (ODECL, FD["ip"]), (FE, FE + "#pragma %s reset\n" % pr)]
XS = {"q": "    t = blk - 1;\n    x = t;\n    t = adxb->f70 + t;\n    pad = x - t % blk;\n",
      "r": "    x = t = blk - 1;\n    t = adxb->f70 + t;\n    pad = x - t % blk;\n",
      "s": "    t = blk - 1;\n    {\n        s32 x = t;\n        t = adxb->f70 + t;\n        pad = x - t % blk;\n    }\n"}
XD = {"x0": "    s32 x;\n    s32 blk;\n", "x1": "    s32 blk;\n    s32 x;\n", "x2": "    s32 pad;\n    s32 x;\n", "x3": "    s32 n;\n    s32 x;\n", "x4": "    s32 t;\n    s32 x;\n"}
for xk, xv in XS.items():
    for dk, dv in XD.items():
        if xk == "s" and dk != "x0":
            continue
        e = ENDX.replace(OT, xv)
        if xk != "s":
            key = {"x0": "    s32 blk;\n", "x1": "    s32 blk;\n", "x2": "    s32 pad;\n", "x3": "    s32 n;\n", "x4": "    s32 t;\n"}[dk]
            e = e.replace(key, dv, 1)
        for pk, pr in {"": None, "L": "opt_lifetimes"}.items():
            r = [(BODY, "            adxb_decend(adxb);\n"), (ODECL, FD["ip"])]
            if pr:
                r += [(FNH, e + "#pragma %s off\n" % pr + FNH), (FE, FE + "#pragma %s reset\n" % pr)]
            else:
                r += [(FNH, e + FNH)]
            REPL["X" + xk + dk + pk] = r
# t as a by-value parameter of the inline, or the caller's local
ENDP = ENDX.replace("static inline void adxb_decend(ADXB adxb) {\n", "static inline void adxb_decend(ADXB adxb, s32 t) {\n").replace("    s32 t;\n", "")
for pk, pdecl in {"ti": "    s32 t;\n    s32 i;\n    AdxbDecHn *pd;\n", "it": "    s32 i;\n    s32 t;\n    AdxbDecHn *pd;\n", "ip": "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n"}.items():
    REPL["T" + pk] = [(BODY, "            adxb_decend(adxb, t);\n"), (ODECL, pdecl), (FNH, ENDP + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
FDCI2 = FDCI.replace("    AdxbDecHn *pd;\n    s32 i;\n", "    s32 i;\n    AdxbDecHn *pd;\n")
for fk, fv in {"a": FDCI, "b": FDCI2}.items():
    for ok in ["fe", "ef"]:
        pre = (fv + ENDP) if ok == "fe" else (ENDP + fv)
        REPL["F" + fk + ok] = [(BODY, "            adxb_decend(adxb, t);\n"), (FDC, "                adxb_fdc(adxb);\n"), (ODECL, "    s32 t;\n"), (FNH, pre + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
TIPB = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, ENDP + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
FDCB = FDC.replace("                pd = adxb->adxpd;\n", "                AdxbDecHn *pd = adxb->adxpd;\n                s32 i;\n\n")
FDCB2 = FDC.replace("                pd = adxb->adxpd;\n", "                s32 i;\n                AdxbDecHn *pd = adxb->adxpd;\n\n")
FDCB3 = FDC.replace("                pd = adxb->adxpd;\n", "                s32 i;\n\n                pd = adxb->adxpd;\n")
FDCB4 = FDC.replace("                pd = adxb->adxpd;\n", "                AdxbDecHn *pd;\n\n                pd = adxb->adxpd;\n")
V = {
 "b1": [(ODECL, "    s32 t;\n"), (FDC, FDCB)],
 "b2": [(ODECL, "    s32 t;\n"), (FDC, FDCB2)],
 "b3": [(ODECL, "    AdxbDecHn *pd;\n    s32 t;\n"), (FDC, FDCB3)],
 "b4": [(ODECL, "    s32 t;\n    AdxbDecHn *pd;\n"), (FDC, FDCB3)],
 "b5": [(ODECL, "    s32 i;\n    s32 t;\n"), (FDC, FDCB4)],
 "b6": [(ODECL, "    s32 t;\n    s32 i;\n"), (FDC, FDCB4)],
 "d1": [(ODECL, "    AdxbDecHn *pd;\n    s32 i;\n    s32 t;\n")],
 "d2": [(ODECL, "    s32 t;\n    AdxbDecHn *pd;\n    s32 i;\n")],
 "d3": [(ODECL, "    AdxbDecHn *pd;\n    s32 t;\n    s32 i;\n")],
}
for k, v in V.items():
    REPL["U" + k] = TIPB + v
FDCFULL = "            if (adxb->fdc != NULL) {\n" + FDC + "            }\n"
assert FDCFULL in _FN if "_FN" in dir() else True
FDCIN = dd(FDCFULL, 8)
names = DECLS["x"]
for pos in range(0, 11):
    for pk, pair in {"pi": ["pd", "i"], "ip": ["i", "pd"]}.items():
        nm = names[:pos] + pair + names[pos:]
        nm = [v for v in nm if v != "t"]
        dl = "".join("    %s %s;\n" % ({"buf": "s16", "pd": "AdxbDecHn"}.get(v, "s32"), ("*" + v) if v in ("buf", "pd") else v) for v in nm)
        E2 = "static inline void adxb_decend(ADXB adxb, s32 t) {\n" + dl + "\n" + FDCIN + dd(BODY, 8) + "}\n\n"
        REPL["W%d%s" % (pos, pk)] = [(FDCFULL + BODY, "            adxb_decend(adxb, t);\n"), (ODECL, "    s32 t;\n"), (FNH, E2 + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
CMPL = "    if (t / blk * adxb->f50 <= nblk) {\n"
for k, rep in {"m1": "    if (adxb->f50 * (t / blk) <= nblk) {\n", "m2": "    if ((t / blk) * adxb->f50 <= nblk) {\n", "m3": "    if (nblk >= t / blk * adxb->f50) {\n", "m4": "    if (!(t / blk * adxb->f50 > nblk)) {\n"}.items():
    e = ENDP.replace(CMPL, rep)
    assert e != ENDP
    REPL["M" + k] = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, e + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n"), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n")]
NB = "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = nblk * blk / adxb->f50;\n    if (t / blk * adxb->f50 <= nblk) {\n"
assert NB in ENDP
for k, rep in {"c1": "    nblk = fn_803C3D4C(adxb->adxpd);\n    nc = adxb->f50;\n    n = nblk * blk / nc;\n    if (t / blk * nc <= nblk) {\n",
               "c2": "    nblk = fn_803C3D4C(adxb->adxpd);\n    nc = adxb->f50;\n    n = nblk * blk / nc;\n    if (nc * (t / blk) <= nblk) {\n"}.items():
    for dk, dpos in {"a": "    s32 nblk;\n", "b": "    s32 blk;\n", "c": "    s32 n;\n"}.items():
        e = ENDP.replace(NB, rep).replace(dpos, dpos + "    s32 nc;\n", 1)
        for pk in ["", "P"]:
            r = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, e + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n"), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n")]
            if pk:
                r[1] = (FNH, e + "#pragma opt_lifetimes off\n#pragma opt_propagation off\n" + FNH)
                r[2] = (FE, FE + "#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n")
            REPL["N" + k + dk + pk] = r
for p2 in ["opt_common_subs", "opt_loop_invariants", "opt_strength_reduction", "opt_dead_assignments", "opt_dead_code"]:
    REPL["Q" + p2[4:9]] = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, ENDP + "#pragma opt_lifetimes off\n#pragma %s off\n" % p2 + FNH), (FE, FE + "#pragma %s reset\n#pragma opt_lifetimes reset\n" % p2), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n")]
REPL["Qptr"] = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, ENDP + "#pragma opt_lifetimes off\n#pragma opt_pointer_analysis on\n" + FNH), (FE, FE + "#pragma opt_pointer_analysis reset\n#pragma opt_lifetimes reset\n"), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n")]
for k, rep in {"q1": "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = nblk * blk / adxb->f50;\n    q = t / blk;\n    if (q * adxb->f50 <= nblk) {\n",
               "q2": "    nblk = fn_803C3D4C(adxb->adxpd);\n    q = t / blk;\n    n = nblk * blk / adxb->f50;\n    if (q * adxb->f50 <= nblk) {\n",
               "q3": "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = nblk * blk / adxb->f50;\n    q = t / blk;\n    if (adxb->f50 * q <= nblk) {\n",
               "q4": "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = nblk * blk;\n    n /= adxb->f50;\n    if (t / blk * adxb->f50 <= nblk) {\n",
               "q5": "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = blk * nblk / adxb->f50;\n    if (t / blk * adxb->f50 <= nblk) {\n"}.items():
    for dk, dpos in {"a": "    s32 nblk;\n", "b": "    s32 n;\n", "c": "    s32 t;\n" if False else "    s32 pad;\n"}.items():
        if k in ("q4", "q5") and dk != "a":
            continue
        e = ENDP.replace(NB, rep)
        if k not in ("q4", "q5"):
            e = e.replace(dpos, dpos + "    s32 q;\n", 1)
        REPL["R" + k + dk] = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, e + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n"), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n")]
ENDQ = ENDP.replace(NB, "    nblk = fn_803C3D4C(adxb->adxpd);\n    n = nblk * blk / adxb->f50;\n    q = t / blk;\n    if (q * adxb->f50 <= nblk) {\n").replace("    s32 nblk;\n", "    s32 nblk;\n    s32 q;\n", 1)
for fk, fv in {"a": FDCI, "b": FDCI2}.items():
    for ok in ["fe", "ef"]:
        pre = (fv + ENDQ) if ok == "fe" else (ENDQ + fv)
        for dk, dv in {"t": "    s32 t;\n", "n": ""}.items():
            if dk == "t":
                r = [(BODY, "            adxb_decend(adxb, t);\n"), (FDC, "                adxb_fdc(adxb);\n"), (ODECL, dv), (FNH, pre + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
            REPL["G" + fk + ok + dk] = r
ENDQ0 = ENDQ.replace("static inline void adxb_decend(ADXB adxb, s32 t) {\n", "static inline void adxb_decend(ADXB adxb) {\n    s32 t;\n")
for pk, pr in {"L": ["opt_lifetimes"], "N": []}.items():
    a = "".join("#pragma %s off\n" % p for p in pr); b = "".join("#pragma %s reset\n" % p for p in pr)
    REPL["H" + pk] = [(BODY, "            adxb_decend(adxb);\n"), (ODECL, "    s32 i;\n    AdxbDecHn *pd;\n"), (FNH, ENDQ0 + a + FNH), (FE, FE + b)]
    REPL["H2" + pk] = [(BODY, "            adxb_decend(adxb);\n"), (ODECL, "    AdxbDecHn *pd;\n    s32 i;\n"), (FNH, ENDQ0 + a + FNH), (FE, FE + b)]
for fk, fv in {"a": FDCI, "b": FDCI2}.items():
    for ok in ["fe", "ef"]:
        pre = (fv + ENDQ0) if ok == "fe" else (ENDQ0 + fv)
        REPL["J" + fk + ok] = [(BODY, "            adxb_decend(adxb);\n"), (FDC, "                adxb_fdc(adxb);\n"), (ODECL, ""), (FNH, pre + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
HLB = [(BODY, "            adxb_decend(adxb);\n"), (FNH, ENDQ0 + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
L0 = "                for (i = 0; i < pd->result * 32; i++) {\n"
LV = {
 "i1": [(FDC, FDC.replace("                pd = adxb->adxpd;\n", "                i = 0;\n                pd = adxb->adxpd;\n").replace(L0, "                for (; i < pd->result * 32; i++) {\n"))],
 "i2": [(FDC, FDC.replace("                fn_803BC218();\n", "                fn_803BC218();\n                i = 0;\n").replace(L0, "                for (; i < pd->result * 32; i++) {\n"))],
 "i3": [(FDC, FDC.replace(L0, "                for (i = 0; i < 32 * pd->result; i++) {\n"))],
 "i4": [(FDC, FDC.replace(L0, "                i = 0;\n                while (i < pd->result * 32) {\n").replace("&pd->p24[i]);\n", "&pd->p24[i]);\n                    i++;\n"))],
 "i5": [(FDC, FDC.replace(L0, "                i = 0;\n                while (i < pd->result * 32) {\n").replace("lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n", "lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]), i++;\n"))],
}
for k, v in LV.items():
    for dk, dv in {"ip": "    s32 i;\n    AdxbDecHn *pd;\n", "pi": "    AdxbDecHn *pd;\n    s32 i;\n"}.items():
        REPL["K" + k + dk] = HLB + [(ODECL, dv)] + v
I1 = LV["i1"]
for dk, dv in {"tip": "    s32 t;\n    s32 i;\n    AdxbDecHn *pd;\n", "itp": "    s32 i;\n    s32 t;\n    AdxbDecHn *pd;\n", "ipt": "    s32 i;\n    AdxbDecHn *pd;\n    s32 t;\n"}.items():
    REPL["Z" + dk] = [(BODY, "            adxb_decend(adxb, t);\n"), (FNH, ENDQ + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n"), (ODECL, dv)] + I1
FDCP = """static inline void adxb_fdc(ADXB adxb, AdxbDecHn *pd) {
    s32 i;

    fn_803BC218();
    for (i = 0; i < pd->result * 32; i++) {
        lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
    }
    fn_803BC1F8();
}

"""
FDCP2 = FDCP.replace("    s32 i;\n\n    fn_803BC218();\n    for (i = 0;", "    s32 i = 0;\n\n    fn_803BC218();\n    for (;")
for fk, fv in {"a": FDCP, "b": FDCP2}.items():
    for ok in ["fe", "ef"]:
        pre = (fv + ENDQ0) if ok == "fe" else (ENDQ0 + fv)
        for ck, call in {"1": "                pd = adxb->adxpd;\n                adxb_fdc(adxb, pd);\n", "2": "                adxb_fdc(adxb, adxb->adxpd);\n"}.items():
            REPL["Y" + fk + ok + ck] = [(BODY, "            adxb_decend(adxb);\n"), (FDC, call), (ODECL, "    AdxbDecHn *pd;\n" if ck == "1" else ""), (FNH, pre + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
FDCFULL2 = FDCFULL.replace(FDC, "")
ENDN = ENDQ0.replace("    blk = adxb->f58;\n", "    if (adxb->fdc != NULL) {\n        adxb_fdc(adxb, adxb->adxpd);\n    }\n    blk = adxb->f58;\n", 1)
for fk, fv in {"a": FDCP, "b": FDCP2}.items():
    REPL["V" + fk] = [(FDCFULL + BODY, "            adxb_decend(adxb);\n"), (ODECL, ""), (FNH, fv + ENDN + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
    REPL["V" + fk + "p"] = [(FDCFULL + BODY, "            adxb_decend(adxb);\n"), (ODECL, ""), (FNH, fv.replace("ADXB adxb, AdxbDecHn *pd) {\n", "ADXB adxb) {\n    AdxbDecHn *pd = adxb->adxpd;\n") + ENDN.replace("adxb_fdc(adxb, adxb->adxpd)", "adxb_fdc(adxb)") + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
FP3 = """static inline void adxb_fdc(ADXB adxb) {
    s32 i = 0;
    AdxbDecHn *pd = adxb->adxpd;

    fn_803BC218();
    for (; i < pd->result * 32; i++) {
        lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);
    }
    fn_803BC1F8();
}

"""
FP4 = FP3.replace("    s32 i = 0;\n    AdxbDecHn *pd = adxb->adxpd;\n", "    s32 i;\n    AdxbDecHn *pd;\n\n    i = 0;\n    pd = adxb->adxpd;\n")
FP5 = FP3.replace("    s32 i = 0;\n    AdxbDecHn *pd = adxb->adxpd;\n", "    AdxbDecHn *pd;\n    s32 i;\n\n    i = 0;\n    pd = adxb->adxpd;\n")
for k, fv in {"3": FP3, "4": FP4, "5": FP5}.items():
    REPL["S" + k] = [(FDCFULL + BODY, "            adxb_decend(adxb);\n"), (ODECL, ""), (FNH, fv + ENDN.replace("adxb_fdc(adxb, adxb->adxpd)", "adxb_fdc(adxb)") + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
DL0 = "    s32 t;\n    s32 blk;\n    s32 nch;\n    s32 pos;\n    s16 *buf;\n    s32 len;\n    s32 ofs;\n    s32 pad;\n    s32 nblk;\n    s32 q;\n    s32 n;\n"
assert DL0 in ENDN
DLL = DL0.rstrip("\n").split("\n")
FDCD = "    if (adxb->fdc != NULL) {\n        adxb_fdc(adxb);\n    }\n"
FDCDIRECT = "    if (adxb->fdc != NULL) {\n        i = 0;\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (; i < pd->result * 32; i++) {\n            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n        }\n        fn_803BC1F8();\n    }\n"
E0 = ENDN.replace("adxb_fdc(adxb, adxb->adxpd)", "adxb_fdc(adxb)")
assert FDCD in E0
for pp in [2, 3, 5, 11]:
    for ip in [0, 2, 3, 11]:
        l = list(DLL)
        ins = sorted([(pp, "    AdxbDecHn *pd;"), (ip, "    s32 i;")], key=lambda x: (x[0], x[1].endswith("i;")))
        for off, (p, txt) in enumerate(ins):
            l.insert(p + off, txt)
        e = E0.replace(DL0, "\n".join(l) + "\n").replace(FDCD, FDCDIRECT)
        REPL["D%d_%d" % (pp, ip)] = [(FDCFULL + BODY, "            adxb_decend(adxb);\n"), (ODECL, ""), (FNH, e + "#pragma opt_lifetimes off\n" + FNH), (FE, FE + "#pragma opt_lifetimes reset\n")]
_d20 = REPL["D2_0"]
_e = _d20[2][1]
for k, (a, b) in {"o1": ("        i = 0;\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (; i <", "        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i <"),
                  "o2": ("        i = 0;\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (; i <", "        pd = adxb->adxpd;\n        i = 0;\n        fn_803BC218();\n        for (; i <")}.items():
    REPL["D2_0" + k] = [_d20[0], _d20[1], (FNH, _e.replace(a, b)), _d20[3]]
_A = "        i = 0;\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (; i <"
for k, b in {"o3": "        pd = adxb->adxpd;\n        fn_803BC218();\n        i = 0;\n        for (; i <",
             "o4": "        fn_803BC218();\n        pd = adxb->adxpd;\n        i = 0;\n        for (; i <",
             "o5": "        i = 0;\n        fn_803BC218();\n        pd = adxb->adxpd;\n        for (; i <"}.items():
    REPL["D2_0" + k] = [_d20[0], _d20[1], (FNH, _e.replace(_A, b)), _d20[3]]
    _d = REPL["D2_3"]
    REPL["D2_3" + k] = [_d[0], _d[1], (FNH, _d[2][1].replace(_A, b)), _d[3]]
_E2 = _e.replace("    s32 i;\n    s32 t;\n", "    s32 t;\n", 1)
for k, b in {"b1": "        s32 i;\n\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (i = 0; i <",
             "b2": "        s32 i = 0;\n\n        pd = adxb->adxpd;\n        fn_803BC218();\n        for (; i <",
             "b3": "        s32 i;\n\n        pd = adxb->adxpd;\n        fn_803BC218();\n        i = 0;\n        for (; i <"}.items():
    REPL["D2_0" + k] = [_d20[0], _d20[1], (FNH, _E2.replace(_A, b)), _d20[3]]
for ok in ["o1", "o3"]:
    base = REPL["D2_0" + ok]
    for p2 in ["opt_common_subs", "opt_propagation", "opt_loop_invariants", "opt_dead_assignments", "opt_strength_reduction"]:
        REPL["D2_0%s_%s" % (ok, p2[4:9])] = [base[0], base[1], (FNH, base[2][1].replace("#pragma opt_lifetimes off\n" + FNH, "#pragma opt_lifetimes off\n#pragma %s off\n" % p2 + FNH)), (FE, FE + "#pragma %s reset\n#pragma opt_lifetimes reset\n" % p2)]
for ok in ["o1", "o3"]:
    base = REPL["D2_0" + ok]
    for ty in ["int", "long", "short", "Sint32"]:
        REPL["D2_0%s_%s" % (ok, ty)] = [base[0], base[1], (FNH, base[2][1].replace("static inline void adxb_decend(ADXB adxb) {\n    s32 i;\n", "static inline void adxb_decend(ADXB adxb) {\n    %s i;\n" % ty)), base[3]]
_o1 = REPL["D2_0o1"][2][1]
CALLL = "            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n"
LOOPH = "        for (i = 0; i < pd->result * 32; i++) {\n"
assert LOOPH in _o1 and CALLL in _o1
SH = {
 "w": [(LOOPH, "        i = 0;\n        while (i < pd->result * 32) {\n"), (CALLL, CALLL + "            i++;\n")],
 "p": [(CALLL, "            lbl_805A6F58(adxb, pd->p20[i], pd->p20 + i, pd->p24 + i);\n")],
 "pp": [(CALLL, "            lbl_805A6F58(adxb, *(pd->p20 + i), pd->p20 + i, pd->p24 + i);\n")],
 "u": [(LOOPH, "        for (i = 0; i < (s32)(pd->result * 32); i++) {\n")],
}
for k, v in SH.items():
    e = _o1
    for a, b in v:
        e = e.replace(a, b)
    REPL["D2_0o1" + k] = [_d20[0], _d20[1], (FNH, e), _d20[3]]
for pos in range(1, 13):
    l = _o1.split("static inline void adxb_decend(ADXB adxb) {\n")[1].split("\n\n")[0].split("\n")
    l2 = [x for x in l if x != "    s32 i;"]
    l2.insert(pos, "    s32 i;")
    e = _o1.replace("\n".join(l), "\n".join(l2))
    REPL["D2_0o1i%d" % pos] = [_d20[0], _d20[1], (FNH, e), _d20[3]]
SH2 = {
 "lab": [(LOOPH, "        i = 0;\n    loop:\n        for (; i < pd->result * 32; i++) {\n")],
 "lab2": [("        fn_803BC218();\n        for (i = 0;", "        fn_803BC218();\n        i = 0;\n        goto loop;\n    loop:\n        for (;")],
 "blk": [(LOOPH, "        i = 0;\n        {\n            for (; i < pd->result * 32; i++) {\n"), ("            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n        }\n", "            lbl_805A6F58(adxb, pd->p20[i], &pd->p20[i], &pd->p24[i]);\n        }\n        }\n")],
}
for k, v in SH2.items():
    e = _o1
    for a, b in v:
        assert a in e, (k, a)
        e = e.replace(a, b)
    REPL["D2_0o1" + k] = [_d20[0], _d20[1], (FNH, e), _d20[3]]

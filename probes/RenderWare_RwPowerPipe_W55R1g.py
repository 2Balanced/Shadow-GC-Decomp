"""Wave 55 (R1): fn_8049C1E0: the struct-field forms of W55R1d/e with the final sum written into a
size variable (colsim leaves the sum's own node r3 for retail's r7 in every graph)."""
import os
SCORE = ["fn_8049C1E0"]
NL = chr(10)
exec(open(os.path.join(os.path.dirname(__file__), "RenderWare_RwPowerPipe_W55R1e.py"), encoding="utf-8").read())
BASEV = {k: REPL[k] for k in ("base", "l_de", "l_debl", "l_blde", "l_bl", "l_te", "l_debl", "l_dete", "l_deblte", "l_detebl")}
CMPS = {
 "c0": None,
 "c1": "            %(T)s += %(B)s;" + NL + "            size = lockSize;" + NL + "            if (%(T)s > lockSize) size = %(T)s;" + NL,
 "c2": "            %(B)s += %(T)s;" + NL + "            size = lockSize;" + NL + "            if (%(B)s > lockSize) size = %(B)s;" + NL,
 "c3": "            %(T)s = %(T)s + %(B)s;" + NL + "            size = lockSize;" + NL + "            if (%(T)s > lockSize) size = %(T)s;" + NL,
}
REPL = {}
for bk, bv in BASEV.items():
    for ck, cv in CMPS.items():
        if cv is None:
            REPL[bk + "_" + ck] = bv
            continue
        t = bv[0][1] if bv else FN
        T = "sz.tempSize" if "sz.tempSize" in t else "tempSize"
        B = "sz.blockSize" if "sz.blockSize" in t else "blockSize"
        old = "            size = lockSize;" + NL + "            if (%s + %s > lockSize) size = %s + %s;" % (T, B, T, B) + NL
        new = cv % {"T": T, "B": B}
        if old not in t:
            continue
        REPL[bk + "_" + ck] = [(FN, t.replace(old, new))]

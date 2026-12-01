NL = chr(10)
A = "                dst[i] = (src[i * 2] >> 8) | (src[i * 2] << 8);" + NL + "                dst2[i] = (src[i * 2 + 1] >> 8) | (src[i * 2 + 1] << 8);" + NL
B = "                dst[i] = (src[i] >> 8) | (src[i] << 8);" + NL
def f(x, k):
    return {
        "m": "((%s >> 8) & 0xFF) | (%s << 8)" % (x, x),
        "u8": "(u8)(%s >> 8) | (%s << 8)" % (x, x),
        "sw": "(%s << 8) | (%s >> 8)" % (x, x),
        "swm": "(%s << 8) | ((%s >> 8) & 0xFF)" % (x, x),
        "u16": "(u16)(%s >> 8) | (u16)(%s << 8)" % (x, x),
        "mm": "((%s >> 8) & 0xFF) | ((%s & 0xFF) << 8)" % (x, x),
        "mm2": "((%s & 0xFF) << 8) | ((%s >> 8) & 0xFF)" % (x, x),
        "s": "((%s & 0xFF) << 8) | (%s >> 8)" % (x, x),
    }[k]
REPL = {}
for k in ("m", "u8", "sw", "swm", "u16", "mm", "mm2", "s"):
    a = "                dst[i] = %s;" % f("src[i * 2]", k) + NL + "                dst2[i] = %s;" % f("src[i * 2 + 1]", k) + NL
    b = "                dst[i] = %s;" % f("src[i]", k) + NL
    REPL[k] = [(A, a), (B, b)]
SCORE = ["fn_803B9A54"]
REPL = {}
for k, e in {
    "c1": "((u32)src[i * 2] >> 8) | (src[i * 2] << 8)",
    "c2": "(src[i * 2] >> 8 & 0xFF) | (src[i * 2] << 8)",
    "c3": "((u32)src[i * 2] >> 8) | ((u32)src[i * 2] << 8)",
    "c4": "(src[i * 2] >> 8U) | (src[i * 2] << 8)",
    "c5": "(u16)((src[i * 2] >> 8) | (src[i * 2] << 8))",
}.items():
    a = "                dst[i] = %s;" % e + NL + "                dst2[i] = (src[i * 2 + 1] >> 8) | (src[i * 2 + 1] << 8);" + NL
    REPL[k] = [(A, a)]
REPL = {}
exprs = {
 "e0": "(X >> 8) | (X << 8)",
 "e1": "((u16)X >> 8) | ((u16)X << 8)",
 "e2": "(u16)(X >> 8) | (u16)(X << 8)",
 "e3": "((u16)X >> 8) | (X << 8)",
 "e4": "(X >> 8) | ((u16)X << 8)",
 "e5": "(u8)((u16)X >> 8) | (X << 8)",
 "e6": "((X >> 8) & 0xFF) | ((X << 8) & 0xFF00)",
 "e7": "((X & 0xFF00) >> 8) | ((X & 0xFF) << 8)",
 "e8": "((X >> 8) & 0x00FF) | ((X << 8) & 0xFF00)",
}
for st in ("u16", "s16"):
    for ek, e in exprs.items():
        for which in ("both", "dst"):
            a1 = e.replace("X", "src[i * 2]")
            a2 = e.replace("X", "src[i * 2 + 1]") if which == "both" else "(src[i * 2 + 1] >> 8) | (src[i * 2 + 1] << 8)"
            b = e.replace("X", "src[i]") if which == "both" else "(src[i] >> 8) | (src[i] << 8)"
            r = [(A, "                dst[i] = %s;" % a1 + NL + "                dst2[i] = %s;" % a2 + NL), (B, "                dst[i] = %s;" % b + NL)]
            if st == "s16":
                r.append(("    u16 *src = (u16 *)adxb->f48;" + NL + "    u16 *dst;" + NL + "    u16 *dst2;" + NL + "    s32 i;" + NL + "    s32 n;" + NL + NL + "    if (adxb->stat == 1 && fn_803C3E5C(adxb->adxpd) == 0) {" + NL + "        adxb->f78(adxb->f7c, &adxb->f68, &adxb->f6c, &adxb->f70);" + NL + "        n = adxb->f60 - adxb->f68;" + NL + "        if (n > adxb->f6c) {" + NL + "            n = adxb->f6c;" + NL + "        }" + NL + "        if (n > adxb->f4c) {" + NL + "            n = adxb->f4c;" + NL + "        }" + NL + "        dst = (u16 *)adxb->f5c + adxb->f68;" + NL + "        if (adxb->nch == 2) {" + NL + "            dst2 = (u16 *)adxb->f5c + (adxb->f64 + adxb->f68);" + NL + "            for (i = 0; i < n; i++) {" + NL + "                dst[i] = (src[i * 2] >> 8)",
                          "    s16 *src = (s16 *)adxb->f48;" + NL + "    u16 *dst;" + NL + "    u16 *dst2;" + NL + "    s32 i;" + NL + "    s32 n;" + NL + NL + "    if (adxb->stat == 1 && fn_803C3E5C(adxb->adxpd) == 0) {" + NL + "        adxb->f78(adxb->f7c, &adxb->f68, &adxb->f6c, &adxb->f70);" + NL + "        n = adxb->f60 - adxb->f68;" + NL + "        if (n > adxb->f6c) {" + NL + "            n = adxb->f6c;" + NL + "        }" + NL + "        if (n > adxb->f4c) {" + NL + "            n = adxb->f4c;" + NL + "        }" + NL + "        dst = (u16 *)adxb->f5c + adxb->f68;" + NL + "        if (adxb->nch == 2) {" + NL + "            dst2 = (u16 *)adxb->f5c + (adxb->f64 + adxb->f68);" + NL + "            for (i = 0; i < n; i++) {" + NL + "                dst[i] = (src[i * 2] >> 8)"))
                r = [r[2], r[0], r[1]]
            REPL["%s_%s_%s" % (st, ek, which)] = r
LOOP = "            for (i = 0; i < n; i++) {" + NL + A + "            }" + NL
REPL = {
 "ptr": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                *dst++ = (src[0] >> 8) | (src[0] << 8);" + NL + "                *dst2++ = (src[1] >> 8) | (src[1] << 8);" + NL + "                src += 2;" + NL + "            }" + NL)],
 "ptr2": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                *dst++ = (*src >> 8) | (*src << 8);" + NL + "                src++;" + NL + "                *dst2++ = (*src >> 8) | (*src << 8);" + NL + "                src++;" + NL + "            }" + NL)],
 "tmp": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                u16 a = src[i * 2];" + NL + "                u16 b = src[i * 2 + 1];" + NL + "                dst[i] = (a >> 8) | (a << 8);" + NL + "                dst2[i] = (b >> 8) | (b << 8);" + NL + "            }" + NL)],
 "tmp2": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                s32 a = src[i * 2];" + NL + "                s32 b = src[i * 2 + 1];" + NL + "                dst[i] = (a >> 8) | (a << 8);" + NL + "                dst2[i] = (b >> 8) | (b << 8);" + NL + "            }" + NL)],
 "tmp3": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                u32 a = src[i * 2];" + NL + "                u32 b = src[i * 2 + 1];" + NL + "                dst[i] = (a >> 8) | (a << 8);" + NL + "                dst2[i] = (b >> 8) | (b << 8);" + NL + "            }" + NL)],
 "tmp4": [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                u16 a;" + NL + "                a = src[i * 2];" + NL + "                dst[i] = (a >> 8) | (a << 8);" + NL + "                a = src[i * 2 + 1];" + NL + "                dst2[i] = (a >> 8) | (a << 8);" + NL + "            }" + NL)],
}
REPL = {}
forms = {"f0": "(a >> 8) | (a << 8)", "f1": "(a << 8) | (a >> 8)", "f2": "(u16)(a >> 8) | (u16)(a << 8)", "f3": "(u16)((a >> 8) | (a << 8))"}
for t in ("u16", "s32", "u32", "s16"):
    for f1k, f1 in forms.items():
        for f2k, f2 in forms.items():
            REPL["%s_%s_%s" % (t, f1k, f2k)] = [(LOOP, "            for (i = 0; i < n; i++) {" + NL + "                %s a;" % t + NL + "                a = src[i * 2];" + NL + "                dst[i] = %s;" % f1 + NL + "                a = src[i * 2 + 1];" + NL + "                dst2[i] = %s;" % f2 + NL + "            }" + NL)]

import itertools
SCORE = ["fn_804026E8"]
NL = chr(10)
SIG = "void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {" + NL
OLD = "".join("    %s;" % d + NL for d in ["Sint32 vid", "Sint32 pstr", "Sint32 seq", "Sint32 tr", "Sint32 code", "void *sfh", "Sint32 tmpRef", "Sint32 type", "Sint32 gopTop", "Sint32 idx"])
def decl(order):
    t = {"sfh": "void *sfh"}
    return "".join("    %s;" % t.get(d, "Sint32 " + d) + NL for d in order)
STACK = ["vid", "pstr", "seq", "tr", "code"]
W = "static inline Sint32 mwsffrm_W(Sint32 r) { return r; }" + NL
WP = "static inline void *mwsffrm_P(void *r) { return r; }" + NL
WRAPS = {
 "w1": [("    if (fn_80401D54(sfh, &vid) != 1", "    if (mwsffrm_W(fn_80401D54(sfh, &vid)) != 1")],
 "w2": [("    if (fn_80401D54(sfh, &vid) != 1", "    if (mwsffrm_W(fn_80401D54(sfh, &vid)) != 1"),
        ("    sfh = fn_80401FEC(buf, len);", "    sfh = mwsffrm_P(fn_80401FEC(buf, len));")],
 "w3": [("    sfh = fn_80401FEC(buf, len);", "    sfh = mwsffrm_P(fn_80401FEC(buf, len));")],
 "w0": [],
}
REPL = {"base": []}
for order in [["gopTop", "tmpRef", "type", "idx", "sfh"], ["gopTop", "tmpRef", "type", "sfh", "idx"], ["idx", "gopTop", "tmpRef", "type", "sfh"], ["tmpRef", "gopTop", "type", "sfh"], ["gopTop", "type", "tmpRef", "sfh"]]:
    o = order if "idx" in order else order + ["idx"]
    for wn, w in WRAPS.items():
        REPL["%s_%s" % ("".join(x[0] for x in order), wn)] = [(OLD, decl(STACK + o)), (SIG, W + WP + SIG)] + w

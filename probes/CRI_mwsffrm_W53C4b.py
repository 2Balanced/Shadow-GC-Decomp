import itertools
SCORE = ["fn_804026E8"]
NL = chr(10)
SIG = "void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {" + NL
OLD = "".join("    %s;" % d + NL for d in ["Sint32 vid", "Sint32 pstr", "Sint32 seq", "Sint32 tr", "Sint32 code", "void *sfh", "Sint32 tmpRef", "Sint32 type", "Sint32 gopTop", "Sint32 idx"])
NEW = "".join("    %s;" % d + NL for d in ["Sint32 vid", "Sint32 pstr", "Sint32 seq", "Sint32 tr", "Sint32 code", "Sint32 gopTop", "Sint32 tmpRef", "Sint32 type", "Sint32 idx", "void *sfh"])
W = "static inline Sint32 mwsffrm_W(Sint32 r) { return r; }" + NL
CALLS = {"a": "fn_80401D54(sfh, &vid)", "b": "fn_80401C64(sfh, 0xE0, &seq)", "c": "fn_80400338(sfh, 0xE0, &pstr)", "d": "fn_8040102C(sfh, &tr)", "e": "fn_803FF848(sfh, 0xE0, &code)"}
REPL = {}
for n in range(1, 4):
    for combo in itertools.combinations("abcde", n):
        r = [(SIG, W + SIG)] + [(CALLS[c] + " != 1", "mwsffrm_W(%s) != 1" % CALLS[c]) for c in combo]
        REPL["o_" + "".join(combo)] = r
        REPL["n_" + "".join(combo)] = [(OLD, NEW)] + r

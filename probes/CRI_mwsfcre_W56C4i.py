SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec", "MWSFCRE_DestroySfd"]
exec(open("probes/CRI_mwsfcre_W56C4c.py").read().split("REPL = {")[0].replace('SCORE = [', 'SCORE0 = ['))
MSG = '        fn_804030F8("E2053001 MWSFD_Malloc: cnt over.");\n'
ERR1 = "static inline void mwsfcre_Err(const char *msg) {\n    fn_804030F8(msg);\n}\n\n"
ERR2 = "static inline void mwsfcre_Err(const char *msg) {\n    msg = (const char *)msg;\n    fn_804030F8(msg);\n}\n\n"
EV = {
 "e0": None,
 "e1": (ERR1, '        mwsfcre_Err("E2053001 MWSFD_Malloc: cnt over.");\n'),
 "e2": (ERR2, '        mwsfcre_Err("E2053001 MWSFD_Malloc: cnt over.");\n'),
 "e3": ("", '        const char *msg = "E2053001 MWSFD_Malloc: cnt over.";\n        fn_804030F8(msg);\n'),
}
MS = {"m0": ("", M(BUMP0, SYS0)), "w2s0": (WK2, M(BUMPI, SYS0)), "w1s0": (WK1, M(BUMPI, SYS0))}
REPL = {}
for mn, (pre, body) in MS.items():
    for en, e in EV.items():
        if e is None:
            REPL[mn + "_" + en] = [(OLDM, pre + body)]
        else:
            REPL[mn + "_" + en] = [(OLDM, e[0] + pre + body.replace(MSG, e[1]))]

SCORE = ["fn_80404038", "fn_8040543C", "fn_8040629C", "mwPlyCreateSofdec"]
exec(open("probes/CRI_mwsfcre_W56C4c.py").read().split("REPL = {")[0].replace('SCORE = [', 'SCORE0 = ['))
MALLOCS = {
    "m0": [],
    "w2s0": [(OLDM, WK2 + M(BUMPI, SYS0))],
    "b0sq": [(OLDM, M(BUMP0, SYSQ0))],
}
F_OLD1 = "    void *p = mwsfcre_Malloc(ply, size);\n"
F_OLD2 = "        p = mwsfcre_Malloc(ply, 0x20000);\n"
CALLERS = {
    "c0": [],
    "c1": [(F_OLD1, "    void *p;\n    {\n        void *q = mwsfcre_Malloc(ply, size);\n        p = q;\n    }\n")],
    "c2": [(F_OLD2, "        {\n            void *q = mwsfcre_Malloc(ply, 0x20000);\n            p = q;\n        }\n")],
    "c12": [(F_OLD1, "    void *p;\n    {\n        void *q = mwsfcre_Malloc(ply, size);\n        p = q;\n    }\n"),
            (F_OLD2, "        {\n            void *q = mwsfcre_Malloc(ply, 0x20000);\n            p = q;\n        }\n")],
    "c12b": [(F_OLD1, "    void *q = mwsfcre_Malloc(ply, size);\n    void *p = q;\n"),
            (F_OLD2, "        q = mwsfcre_Malloc(ply, 0x20000);\n        p = q;\n")],
}
REPL = {}
for mn, mr in MALLOCS.items():
    for cn, cr in CALLERS.items():
        REPL[mn + "_" + cn] = mr + cr

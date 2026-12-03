import itertools
F0 = open(__file__.replace("probes/CRI_cft_W52c5b.py", "src/CRI/cft.c").replace("probes\CRI_cft_W52c5b.py", "src\CRI\cft.c"), newline="").read().replace("\r\n", "\n")
i = F0.index("void fn_80409E1C(Float32 (*tbl)[4]) {")
j = F0.index("\n}\n", i) + 3
OLD = F0[i:j]
LOOP = """    for (i = 0; i < 256; i++) {
        cft_key.tbl0[i][1] = m[0] * (Float32)r0[i];
        cft_key.tbl0[i][2] = m[3] * (Float32)r0[i];
        cft_key.tbl0[i][3] = m[6] * (Float32)r0[i];
        cft_key.tbl0[i][0] = 255.0f;
        cft_key.tbl1[i][1] = m[1] * ((Float32)r1[i] - 128.0f);
        cft_key.tbl1[i][2] = m[4] * ((Float32)r1[i] - 128.0f);
        cft_key.tbl1[i][3] = m[7] * ((Float32)r1[i] - 128.0f);
        cft_key.tbl2[i][1] = m[2] * ((Float32)r2[i] - 128.0f);
        cft_key.tbl2[i][2] = m[5] * ((Float32)r2[i] - 128.0f);
        cft_key.tbl2[i][3] = m[8] * ((Float32)r2[i] - 128.0f);
    }
"""
P = {"m": "Float32 *m", "r0": "Uint8 *r0", "r1": "Uint8 *r1", "r2": "Uint8 *r2"}
A = {"m": "cft_key.inv", "r0": "cft_key.ramp0", "r1": "cft_key.ramp1", "r2": "cft_key.ramp2"}
REPL = {}
for perm in [("m", "r0", "r1", "r2"), ("r0", "r1", "r2", "m"), ("r2", "r1", "r0", "m"), ("m", "r2", "r1", "r0")]:
    name = "_".join(perm)
    inl = "static inline void cft_MakeKeyTbl(%s) {\n    Sint32 i;\n%s}\n\n" % (", ".join(P[p] for p in perm), LOOP)
    new = inl + """void fn_80409E1C(Float32 (*tbl)[4]) {
    cft_key.tbl0 = tbl;
    cft_key.tbl1 = tbl + 0x100;
    cft_key.tbl2 = tbl + 0x200;
    fn_8040A630(cft_key.ramp0, cft_key.ramp1, cft_key.ramp2);
    fn_8040A4A8(cft_mtx, cft_key.inv);
    cft_MakeKeyTbl(%s);
}
""" % ", ".join(A[p] for p in perm)
    REPL[name] = [(OLD, new)]
SCORE = ["fn_80409E1C"]

SYMBOLS = {"fn_80409E1C": "void fn_80409E1C(Float32 (*tbl)[4]) {"}
HEAD = """
    Sint32 i;
%s
    cft_key.tbl0 = tbl;
    cft_key.tbl1 = tbl + 0x100;
    cft_key.tbl2 = tbl + 0x200;
    fn_8040A630(cft_key.ramp0, cft_key.ramp1, cft_key.ramp2);
    fn_8040A4A8(cft_mtx, cft_key.inv);
%s
    for (i = 0; i < 256; i++) {
        cft_key.tbl0[i][1] = m[0] * (Float32)*r0;
        cft_key.tbl0[i][2] = m[3] * (Float32)*r0;
        cft_key.tbl0[i][3] = m[6] * (Float32)*r0%s;
        cft_key.tbl0[i][0] = 255.0f;
        cft_key.tbl1[i][1] = m[1] * ((Float32)*r1 - 128.0f);
        cft_key.tbl1[i][2] = m[4] * ((Float32)*r1 - 128.0f);
        cft_key.tbl1[i][3] = m[7] * ((Float32)*r1%s - 128.0f);
        cft_key.tbl2[i][1] = m[2] * ((Float32)*r2 - 128.0f);
        cft_key.tbl2[i][2] = m[5] * ((Float32)*r2 - 128.0f);
        cft_key.tbl2[i][3] = m[8] * ((Float32)*r2%s - 128.0f);%s
    }
"""
D1 = "    Uint8 *r0;\n    Uint8 *r1;\n    Uint8 *r2;\n    Float32 *m;"
D2 = "    Float32 *m;\n    Uint8 *r2;\n    Uint8 *r1;\n    Uint8 *r0;"
A1 = "    r0 = cft_key.ramp0;\n    r1 = cft_key.ramp1;\n    r2 = cft_key.ramp2;\n    m = cft_key.inv;"
A2 = "    m = cft_key.inv;\n    r0 = cft_key.ramp0;\n    r1 = cft_key.ramp1;\n    r2 = cft_key.ramp2;"
V = {}
for dn, d in [("d1", D1), ("d2", D2)]:
    for an, a in [("a1", A1), ("a2", A2)]:
        V[dn + an + "pp"] = HEAD % (d, a, "++", "++", "++", "")
        V[dn + an + "inc"] = HEAD % (d, a, "", "", "", "\n        r0++;\n        r1++;\n        r2++;")
BODIES = {"fn_80409E1C": V}

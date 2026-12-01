SYMBOLS = {"fn_80409E1C": "void fn_80409E1C(Float32 (*tbl)[4]) {"}
HEAD = """    Sint32 i;
    Uint8 *a;
    Uint8 *b;
    Uint8 *c;
    Float32 *m;
    cft_key.tbl0 = tbl;
    cft_key.tbl1 = tbl + 0x100;
    cft_key.tbl2 = tbl + 0x200;
    fn_8040A630(cft_key.ramp0, cft_key.ramp1, cft_key.ramp2);
    fn_8040A4A8(cft_mtx, cft_key.inv);
    a = cft_key.ramp0;
    b = cft_key.ramp1;
    c = cft_key.ramp2;
    m = cft_key.inv;
"""
BODY = """    for (i = 0; i < 256; i++) {
        cft_key.tbl0[i][1] = m[0] * (Float32)*a;
        cft_key.tbl0[i][2] = m[3] * (Float32)*a;
        cft_key.tbl0[i][3] = m[6] * (Float32)*a++;
        cft_key.tbl0[i][0] = 255.0f;
        cft_key.tbl1[i][1] = m[1] * ((Float32)*b - 128.0f);
        cft_key.tbl1[i][2] = m[4] * ((Float32)*b - 128.0f);
        cft_key.tbl1[i][3] = m[7] * ((Float32)*b++ - 128.0f);
        cft_key.tbl2[i][1] = m[2] * ((Float32)*c - 128.0f);
        cft_key.tbl2[i][2] = m[5] * ((Float32)*c - 128.0f);
        cft_key.tbl2[i][3] = m[8] * ((Float32)*c++ - 128.0f);
    }
"""
V = {"p1": HEAD + BODY, "p2": HEAD + BODY.replace("m[0] *", "cft_key.inv[0] *")}
BODIES = {"fn_80409E1C": V}

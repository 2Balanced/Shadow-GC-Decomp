import os
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "CRI", "cft.c"), newline="").read().replace("\r\n", "\n")
OLD = SRC[SRC.index("void fn_80409E1C(Float32 (*tbl)[4]) {\n"):SRC.index("/* SFX's alpha conversion callback")]
DECL = "static CftKey cft_key;\n"
VARS = {
 "a": "static Float32 cft_x[9];\nstatic Float32 cft_inv[9];\nstatic Float32 (*cft_tbl2)[4];\nstatic Float32 (*cft_tbl1)[4];\nstatic Float32 (*cft_tbl0)[4];\nstatic Uint8 cft_ramp2[256];\nstatic Uint8 cft_ramp1[256];\nstatic Uint8 cft_ramp0[256];\n",
 "r": "static Uint8 cft_ramp0[256];\nstatic Uint8 cft_ramp1[256];\nstatic Uint8 cft_ramp2[256];\nstatic Float32 (*cft_tbl0)[4];\nstatic Float32 (*cft_tbl1)[4];\nstatic Float32 (*cft_tbl2)[4];\nstatic Float32 cft_inv[9];\nstatic Float32 cft_x[9];\n",
}
BODY = """void fn_80409E1C(Float32 (*tbl)[4]) {
    Sint32 i;
    cft_tbl0 = tbl;
    cft_tbl1 = tbl + 0x100;
    cft_tbl2 = tbl + 0x200;
    fn_8040A630(cft_ramp0, cft_ramp1, cft_ramp2);
    fn_8040A4A8(cft_mtx, cft_inv);
    for (i = 0; i < 256; i++) {
        cft_tbl0[i][1] = cft_inv[0] * (Float32)cft_ramp0[i];
        cft_tbl0[i][2] = cft_inv[3] * (Float32)cft_ramp0[i];
        cft_tbl0[i][3] = cft_inv[6] * (Float32)cft_ramp0[i];
        cft_tbl0[i][0] = 255.0f;
        cft_tbl1[i][1] = cft_inv[1] * ((Float32)cft_ramp1[i] - 128.0f);
        cft_tbl1[i][2] = cft_inv[4] * ((Float32)cft_ramp1[i] - 128.0f);
        cft_tbl1[i][3] = cft_inv[7] * ((Float32)cft_ramp1[i] - 128.0f);
        cft_tbl2[i][1] = cft_inv[2] * ((Float32)cft_ramp2[i] - 128.0f);
        cft_tbl2[i][2] = cft_inv[5] * ((Float32)cft_ramp2[i] - 128.0f);
        cft_tbl2[i][3] = cft_inv[8] * ((Float32)cft_ramp2[i] - 128.0f);
    }
}

"""
REPL = {}
for k, v in VARS.items():
    REPL[k] = [(DECL, v), (OLD, BODY)]
SCORE = ["fn_80409E1C"]
SI = """/* Stand-in (dropped by the link): puts the table state in retail's .bss order. */
void cft_bss_order(void) {
    cft_x[0] = 0.0f;
    cft_inv[0] = 0.0f;
    cft_tbl2 = 0;
    cft_tbl1 = 0;
    cft_tbl0 = 0;
    cft_ramp2[0] = 0;
    cft_ramp1[0] = 0;
    cft_ramp0[0] = 0;
}

"""
REPL = {}
for k, v in VARS.items():
    REPL[k + "si"] = [(DECL, v), (OLD, SI + BODY)]

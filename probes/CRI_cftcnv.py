SYMBOLS = {"fn_80409D20": "void fn_80409D20(void) {",
           "fn_80409C84": "void fn_80409C84(CftFrm *frm, CftSrc *src, Uint32 *mode) {"}
D = {}
D["ptr"] = """    Sint32 i;
    Float32 *y = cft_coef.y;
    Float32 *cbg = cft_coef.cb_g;
    Float32 *cbb = cft_coef.cb_b;
    Float32 *crr = cft_coef.cr_r;
    Float32 *crg = cft_coef.cr_g;
    for (i = 0; i < 256; i++) {
        *y++ = 1.164f * (Float32)(i - 16);
        *cbg++ = -0.392f * (Float32)(i - 128);
        *cbb++ = 2.017f * (Float32)(i - 128);
        *crr++ = 1.596f * (Float32)(i - 128);
        *crg++ = -0.813f * (Float32)(i - 128);
    }
"""
D["ptr2"] = """    Sint32 i;
    Float32 *y, *cbg, *cbb, *crr, *crg;
    y = cft_coef.y;
    cbg = cft_coef.cb_g;
    cbb = cft_coef.cb_b;
    crr = cft_coef.cr_r;
    crg = cft_coef.cr_g;
    for (i = 0; i < 256; i++) {
        y[i] = 1.164f * (Float32)(i - 16);
        cbg[i] = -0.392f * (Float32)(i - 128);
        cbb[i] = 2.017f * (Float32)(i - 128);
        crr[i] = 1.596f * (Float32)(i - 128);
        crg[i] = -0.813f * (Float32)(i - 128);
    }
"""
C = {}
C["init"] = """    Uint32 m = *mode;
    CftArg arg = {0};
    CftDst dst = {0};
    dst.f00 = frm->f04;
    dst.f04 = frm->f14;
    dst.f08 = frm->f24;
    dst.f0C = frm->f10;
    dst.f10 = frm->f20;
    dst.f14 = frm->f30;
    arg.f00 = src->f04;
    arg.f04 = src->f08;
    arg.f08 = src->f0C;
    arg.f0C = src->f10;
    if (m == 0) {
        fn_8040977C(&dst, &arg);
    } else {
        fn_804091B4(&dst, &arg);
    }
"""
C["agg"] = """    CftDst dst = {frm->f04, frm->f14, frm->f24, frm->f10, frm->f20, frm->f30};
    CftArg arg = {src->f04, src->f08, src->f0C, src->f10};
    if (*mode == 0) {
        fn_8040977C(&dst, &arg);
    } else {
        fn_804091B4(&dst, &arg);
    }
"""
C["agg2"] = """    CftArg arg = {src->f04, src->f08, src->f0C, src->f10};
    CftDst dst = {frm->f04, frm->f14, frm->f24, frm->f10, frm->f20, frm->f30};
    if (*mode == 0) {
        fn_8040977C(&dst, &arg);
    } else {
        fn_804091B4(&dst, &arg);
    }
"""
BODIES = {"fn_80409D20": D, "fn_80409C84": C}
HDR = {}
REPL = {}

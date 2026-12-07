"""Wave 53 (agent S1): ScreenReport with the wave 52/53 levers."""
SCORE = ['ScreenReport']
CLR = '''        for (i = 0; i < 24; ++i) {
            j = 24 * (i / 8) + (i % 8);
            image[j + 0] = 0;
            image[j + 8] = 0;
            image[j + 16] = 0;
        }'''
SIG = 'static void ScreenReport(void *xfb,'
DECL = '    u32 i;\n    s32 xpos;\n'
LS = '    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n'
REPL = {
    'clr_block_i': [(CLR, CLR.replace('        for (i = 0; i < 24; ++i) {\n            j', '        {\n        u32 m;\n        for (m = 0; m < 24; ++m) {\n            j').replace('(i / 8) + (i % 8)', '(m / 8) + (m % 8)').replace('        }', '        }\n        }', 1)) ],
    'clr_block_ij': [(CLR, '''        {
            u32 m;
            u32 q;
            for (m = 0; m < 24; ++m) {
                q = 24 * (m / 8) + (m % 8);
                image[q + 0] = 0;
                image[q + 8] = 0;
                image[q + 16] = 0;
            }
        }''')],
    'clr_inline_cp': [(SIG, '''static inline void ClearImage(u32 *image) {
    u32 i;
    u32 j;

    for (i = 0; i < 24; ++i) {
        j = 24 * (i / 8) + (i % 8);
        image[j + 0] = 0;
        image[j + 8] = 0;
        image[j + 16] = 0;
    }
}

''' + SIG), (CLR, '        ClearImage(image);')],
    'ls_inline_cp': [(SIG, '''static inline u8 *LineStart(const s32 *y, void *xfb, u16 xfbW, s32 x) {
    return (u8 *)xfb + (*y * xfbW + x) * 2;
}

''' + SIG), (LS, '    ptr = LineStart(&y, xfb, xfbW, x);\n')],
    'yuv_cptr': [(SIG, '''static inline u8 Luma(const GXColor *c) {
    return c->r;
}

''' + SIG), ('(s32)(yuv.r * (texel * 239))', '(s32)(Luma(&yuv) * (texel * 239))')],
}
PRE = '/* Draws `string` with the IPL font'
END = '\nstatic void ConfigureVideo('
for p in ('opt_lifetimes', 'opt_propagation', 'opt_common_subs', 'opt_loop_invariants', 'opt_strength_reduction'):
    REPL['pr_' + p] = [(PRE, '#pragma %s off\n' % p + PRE), (END, '\n#pragma %s reset\n' % p + END)]
REPL['chain0'] = [(CLR, CLR.replace('            image[j + 0] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;', '            image[j + 0] = image[j + 8] = image[j + 16] = 0;'))]
REPL['chain1'] = [(CLR, CLR.replace('            image[j + 0] = 0;\n            image[j + 8] = 0;\n            image[j + 16] = 0;', '            image[j + 16] = image[j + 8] = image[j + 0] = 0;'))]
REPL['ptr_cmp'] = [('        if (xfbW - 48 < xpos) {', '        if (xpos > xfbW - 48) {')]
REPL['y_cmp'] = [('    if (xfbH - 24 < y) {', '    if (y > xfbH - 24) {')]

"""Wave 54 (agent S1): ScreenReport with the wave 53 levers not tried on it yet."""
SCORE = ['ScreenReport']
SIG = 'static void ScreenReport(void *xfb,'
PRE = '/* Draws `string` with the IPL font'
END = '\nstatic void ConfigureVideo('
CALL = '        string = fn_8037490C(string, image, 0, 6, &width);'
PROTO = '''static void ScreenReport(void *xfb, u16 xfbW, u16 xfbH, GXColor yuv, s32 x, s32 y, s32 leading,
                         char *string) {'''
def proto(new):
    return [(PROTO, new)]
REPL = {
    'pr_lt_prop': [(PRE, '#pragma opt_lifetimes off\n#pragma opt_propagation off\n' + PRE),
                   (END, '\n#pragma opt_propagation reset\n#pragma opt_lifetimes reset\n' + END)],
    'pr_dead_end': [('        xpos += width;\n    }\n}', '        xpos += width;\n    }\n#pragma opt_dead_assignments off\n}\n#pragma opt_dead_assignments reset')],
    'c_leading': proto(PROTO.replace('s32 leading', 'const s32 leading')),
    'c_x': proto(PROTO.replace('s32 x,', 'const s32 x,')),
    'c_xfb': proto(PROTO.replace('void *xfb,', 'void *const xfb,')),
    'c_xfbW': proto(PROTO.replace('u16 xfbW', 'const u16 xfbW')),
    'c_xfbH': proto(PROTO.replace('u16 xfbH', 'const u16 xfbH')),
    'c_yuv': proto(PROTO.replace('GXColor yuv', 'const GXColor yuv')),
    'c_all': proto(PROTO.replace('void *xfb,', 'void *const xfb,').replace('u16 xfbW', 'const u16 xfbW').replace('u16 xfbH', 'const u16 xfbH').replace('s32 x,', 'const s32 x,').replace('s32 leading', 'const s32 leading')),
    'u_leading': proto(PROTO.replace('s32 leading', 'u32 leading')),
    'keep_call': [(SIG, 'static inline char *KeepStr(char *s) {\n    return s;\n}\n\n' + SIG),
                  (CALL, '        string = KeepStr(fn_8037490C(string, image, 0, 6, &width));')],
    'keep_width': [(SIG, 'static inline s32 KeepW(const s32 *w) {\n    return *w;\n}\n\n' + SIG),
                   ('        ptr += width * 2;\n        xpos += width;', '        ptr += KeepW(&width) * 2;\n        xpos += KeepW(&width);')],
    'keep_xpos0': [(SIG, 'static inline s32 KeepX(const s32 *v) {\n    return *v;\n}\n\n' + SIG),
                   ('    xpos = x;\n', '    xpos = KeepX(&x);\n')],
    'keep_xfb': [(SIG, 'static inline u8 *KeepB(void *const *p) {\n    return (u8 *)*p;\n}\n\n' + SIG),
                 ('    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n', '    ptr = KeepB(&xfb) + (y * xfbW + x) * 2;\n')],
    'c_leading_lt': [(PROTO, PROTO.replace('s32 leading', 'const s32 leading')), (PRE, '#pragma opt_lifetimes off\n' + PRE), (END, '\n#pragma opt_lifetimes reset\n' + END)],
}
ODD = '''                    if ((xpos + k) % 2) {
                        ptr[n - 1] = yuv.g;
                        ptr[n + 1] = yuv.b;
                    } else {
                        ptr[n - 1] = yuv.b;
                        ptr[n + 1] = yuv.g;
                    }'''
PODD = '''                    if ((xpos + k) % 2) {
                        p = ptr + n;
                        p[-1] = yuv.g;
                        p[1] = yuv.b;
                    } else {
                        p = ptr + n;
                        p[-1] = yuv.b;
                        p[1] = yuv.g;
                    }'''
REPL['nl_swap'] = [('            ++string;\n            y += leading;', '            y += leading;\n            ++string;')]
REPL['p_top'] = [(ODD, PODD), ('    u32 n;\n', '    u32 n;\n    u8 *p;\n')]
REPL['p_first'] = [(ODD, PODD), ('    u32 i;\n    s32 xpos;\n', '    u8 *p;\n    u32 i;\n    s32 xpos;\n')]
REPL['p_blocks'] = [(ODD, PODD.replace('                        p = ptr + n;', '                        u8 *p = ptr + n;').replace('{\n                        u8', '{\n                        u8'))]
REPL['p_top_lt'] = REPL['p_top'] + [(PRE, '#pragma opt_lifetimes off\n' + PRE), (END, '\n#pragma opt_lifetimes reset\n' + END)]

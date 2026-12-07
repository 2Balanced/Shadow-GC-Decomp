"""Wave 55 (agent S1): ScreenReport with the parameter xfb as the stepped line pointer and a
local keeping the frame buffer's base (colsim wants the pointer numbered right after xfb)."""
SCORE = ['ScreenReport']
PROTO = 'static void ScreenReport(void *xfb, u16 xfbW'
DECLP = '    s32 xpos;\n    u8 *ptr;\n'
LS = '    ptr = (u8 *)xfb + (y * xfbW + x) * 2;\n'
LBL = '\nnext:\n'
BODY_PTR = ['ptr[n]', 'ptr[n - 1]', 'ptr[n + 1]', 'ptr[n - 1]', 'ptr[n + 1]', '        ptr += width * 2;\n']


def stepped(param='u8 *xfb', decl='    u8 *base;\n', where='p', init='    base = xfb;\n',
            ls='    xfb = base + (y * xfbW + x) * 2;\n'):
    r = [(PROTO, PROTO.replace('void *xfb', param))]
    if where == 'p':
        r.append((DECLP, '    s32 xpos;\n' + decl))
    else:
        r.append((DECLP, '    s32 xpos;\n'))
        if where == 'first':
            r.append(('    u32 i;\n    s32 xpos;\n', decl + '    u32 i;\n    s32 xpos;\n'))
        else:
            r.append(('    u32 n;\n', '    u32 n;\n' + decl))
    r.append((LBL, '\n' + init + 'next:\n'))
    r.append((LS, ls))
    for t in BODY_PTR:
        r.append((t, t.replace('ptr', 'xfb')))
    return r


REPL = {
    'st_p': stepped(),
    'st_first': stepped(where='first'),
    'st_last': stepped(where='last'),
    'st_initdecl': stepped(decl='    u8 *base = xfb;\n', init=''),
    'st_initdecl_first': stepped(decl='    u8 *base = xfb;\n', init='', where='first'),
    'st_void': stepped(decl='    void *base;\n', ls='    xfb = (u8 *)base + (y * xfbW + x) * 2;\n'),
}

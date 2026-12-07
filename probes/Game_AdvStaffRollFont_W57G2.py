"""Wave 57 (agent G2): ParseHex's text[1] hoist (see the unit's notes): the pointer through a
struct, non-const pointers, and the read through a pointer loaded from memory."""
SCORE = ['fn_803424B0__Q37AdvReal9StaffRoll16UnkFont_803424B0FPCc']
H = '''static inline u8 ParseHex(const char *text) {
    s32 digits[2] = {0, 0};
    for (int i = 0; i < 2; i++) {
        if (text[1] >= '0' && text[1] <= '9') {
            digits[i] = text[1] - '0';
        } else if (text[1] >= 'a' && text[1] <= 'f') {
            digits[i] = text[1] - 'a' + 10;
        } else if (text[1] >= 'A' && text[1] <= 'F') {
            digits[i] = text[1] - 'A' + 10;
        }
    }
    return digits[0] << 8 | digits[1];
}'''
def body(sig, rd, pre=''):
    return [(H, H.replace('static inline u8 ParseHex(const char *text) {', sig + pre).replace('text[1]', rd))]
CALLS = '''        u8 red = ParseHex(p);
        u8 green = ParseHex(p + 2);
        u8 blue = ParseHex(p + 4);'''
def calls(fmt):
    return [(CALLS, '        u8 red = ParseHex(%s);\n        u8 green = ParseHex(%s);\n        u8 blue = ParseHex(%s);' % (fmt % 'p', fmt % '(p + 2)', fmt % '(p + 4)'))]
REPL = {
    'base': [],
    'nc': body('static inline u8 ParseHex(char *text) {', 'text[1]') + calls('(char *)%s'),
    'ncp': body('static inline u8 ParseHex(char *text) {', 'text[1]') + calls('(char *)%s') +
           [('    const char *p = text + 1;', '    char *p = (char *)text + 1;')] ,
    'st': body('struct HexCursor { const char *text; };\nstatic inline u8 ParseHex(HexCursor cur) {', 'cur.text[1]') + calls('(HexCursor){%s}'),
    'arr': body('static inline u8 ParseHex(const char *text) {', 'texts[0][1]', '\n    const char *texts[1] = {text};'),
    'u8p': body('static inline u8 ParseHex(const u8 *text) {', '(s8)text[1]') + calls('(const u8 *)%s'),
    's8p': body('static inline u8 ParseHex(const s8 *text) {', 'text[1]') + calls('(const s8 *)%s'),
}
RET = '    return digits[0] << 8 | digits[1];\n}'
INIT = '    s32 digits[2] = {0, 0};\n'
COMB = 'static inline u8 Combine(const s32 *d) {\n    return d[0] << 8 | d[1];\n}\n\n'
REPL.update({
    'a1': [(RET, '    const s32 *d = digits;\n    return d[0] << 8 | d[1];\n}')],
    'a2': [(RET, '    return *digits << 8 | digits[1];\n}')],
    'a3': [(INIT, INIT + '    (void)&digits;\n')],
    'a4': [(H, COMB + H), (RET, '    return Combine(digits);\n}')],
    'a6': [(RET, '    s32 (&d)[2] = digits;\n    return d[0] << 8 | d[1];\n}')],
    'a7': [(RET, '    return *(digits + 0) << 8 | *(digits + 1);\n}')],
})
FA = '// fn_803424B0: parse escape\n'
FE = '    return p;\n}\n'
def prag(*ps):
    on = ''.join('#pragma %s\n' % p for p in ps)
    off = ''.join('#pragma %s reset\n' % p.split()[0] for p in ps)
    return [(FA, FA + on), (FE, FE + off)]
REPL.update({
    'l3li': prag('optimization_level 3', 'opt_loop_invariants off'),
    'l3sr': prag('optimization_level 3', 'opt_strength_reduction off'),
    'l3cs': prag('optimization_level 3', 'opt_common_subs off'),
    'l3pa': prag('optimization_level 3', 'opt_pointer_analysis off'),
    'l3pr': prag('optimization_level 3', 'opt_propagation off'),
    'l3lt': prag('optimization_level 3', 'opt_lifetimes off'),
    'l3da': prag('optimization_level 3', 'opt_dead_assignments off'),
    'l3ul': prag('optimization_level 3', 'opt_unroll_loops off'),
})

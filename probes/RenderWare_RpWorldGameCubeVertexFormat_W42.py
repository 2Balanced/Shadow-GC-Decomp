r'''Wave 42: fn_8046FF34 (GXSetVtxDesc on the descriptor copy): retail's shifted masks of the
texture-matrix and colour cases reuse the register of the constant they shift; the SET_FIELD
macro's statement forms.'''
SCORE = ["fn_8046FF34", "fn_8046F6CC"]
OLD = r'''#define SET_FIELD(reg, mask, value) \
    do {                            \
        (reg) &= ~(mask);           \
        (reg) |= (value) & (mask);  \
    } while (0)
'''
def m(a, b):
    return [(OLD, r'''#define SET_FIELD(reg, mask, value) \
    do {                            \
        %s \
        %s \
    } while (0)
''' % (a, b))]
REPL = {
    "assign_form": m("(reg) = (reg) & ~(mask);", "(reg) = (reg) | ((value) & (mask));"),
    "assign_form2": m("(reg) = ~(mask) & (reg);", "(reg) = ((value) & (mask)) | (reg);"),
    "andnot_first": m("(reg) &= ~(mask);", "(reg) |= (mask) & (value);"),
    "local_mask": [(OLD, r'''#define SET_FIELD(reg, mask, value) \
    do {                            \
        u32 _mask = (mask);         \
        (reg) &= ~_mask;            \
        (reg) |= (value) & _mask;   \
    } while (0)
''')],
}
REPL["notfirst_only"] = m("(reg) = ~(mask) & (reg);", "(reg) |= (value) & (mask);")
REPL["base"] = []
CLRCASE = r'''    case GX_VA_CLR1: {
        u32 num = 0;
        SET_FIELD(desc->vcdLo, 0x6000 << (attr - GX_VA_CLR0), type << (attr + 2));
'''
REPL["clr_num_late"] = [(CLRCASE, r'''    case GX_VA_CLR1: {
        u32 num;
        SET_FIELD(desc->vcdLo, 0x6000 << (attr - GX_VA_CLR0), type << (attr + 2));
        num = 0;
''')]
REPL["both"] = m("(reg) = ~(mask) & (reg);", "(reg) |= (value) & (mask);") + [(CLRCASE, r'''    case GX_VA_CLR1: {
        u32 num;
        SET_FIELD(desc->vcdLo, 0x6000 << (attr - GX_VA_CLR0), type << (attr + 2));
        num = 0;
''')]

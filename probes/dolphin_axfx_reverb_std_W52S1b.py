"""Wave 52 (agent S1), on the committed source (cse form): neighbour adders around the comb size."""
SCORE = ['fn_80387898']
AW = ('static inline void DLsetdelay(', 'static inline void *AXFXAlloc(u32 size) {\n    return __AXFXAlloc(size);\n}\n\nstatic inline void DLsetdelay(')
MW = ('static inline void DLsetdelay(', 'static inline void Clear(void *p, u32 n) {\n    memset(p, 0, n);\n}\n\nstatic inline void DLsetdelay(')
S = '(length + 2) * sizeof(f32)'
REPL = {
    'alloc': [AW, ('dl->inputs = __AXFXAlloc(' + S + ');', 'dl->inputs = AXFXAlloc(' + S + ');')],
    'clear': [MW, ('memset(dl->inputs, 0, ' + S + ');', 'Clear(dl->inputs, ' + S + ');')],
    'ptr_local': [('    dl->inputs = __AXFXAlloc(' + S + ');\n    if (dl->inputs == NULL) {', '    dl->inputs = __AXFXAlloc(' + S + ');\n    if (!dl->inputs) {')],
    'ret_int': [('static inline BOOL DLcreate(', 'static inline int DLcreate(')],
    'pow_cast': [('powf(10.0f, (lens[k] * -3) / (32000.0f * time));', 'powf(10.0f, (f32)(lens[k] * -3) / (32000.0f * time));')],
    'dl_ptr_C': [('            if (!DLcreate(&rv->C[k + i * 2], lens[k])) {', '            if (!DLcreate(rv->C + k + i * 2, lens[k])) {')],
    'setdelay_inl_arg': [('DLsetdelay(dl, (length + 2) >> 1);', 'DLsetdelay(dl, (s32)((length + 2) >> 1));')],
    'lens_u32': [('static s32 lens[4]', 'static u32 lens[4]')],
}

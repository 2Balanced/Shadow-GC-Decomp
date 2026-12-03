"""Wave 52 (agent S1): ReverbHICreate with reverb_std's wave 52 levers (PreDelaySize inline result for
the pre-delay sizes, DLcreate taking the table length and adding 2 itself)."""
SCORE = ['fn_80386990']
SW = ('static inline void DLsetdelay(', 'static inline s32 PreDelaySize(AXFX_REVHI_WORK *rv) {\n    return rv->preDelayTime * sizeof(f32);\n}\n\nstatic inline void DLsetdelay(')
PS1 = ('__AXFXAlloc(rv->preDelayTime * sizeof(f32));', '__AXFXAlloc(PreDelaySize(rv));')
PS2 = ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'memset(rv->preDelayLine[i], 0, PreDelaySize(rv));')
LOC = '    s32 size = length * sizeof(f32);\n'
NS = [(LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = (length + 2) * sizeof(f32);\n    dl->inputs = __AXFXAlloc((length + 2) * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, (length + 2) * sizeof(f32));'), ('DLsetdelay(dl, length >> 1);', 'DLsetdelay(dl, (length + 2) >> 1);'),
      ('lens[k] + 2)', 'lens[k])'), ('lens[k + 3] + 2)', 'lens[k + 3])'), ('lens[i + 5] + 2)', 'lens[i + 5])')]
KI = ('    u8 i;\n    u8 k;\n', '    u8 k;\n    u8 i;\n')
REPL = {
    'size': [SW, PS1, PS2],
    'size_ki': [SW, PS1, PS2, KI],
    'cse': NS,
    'size_cse': [SW, PS1, PS2] + NS,
    'size_cse_ki': [SW, PS1, PS2, KI] + NS,
}

AW = ('static inline void DLsetdelay(', 'static inline void *AXFXAlloc(u32 size) {\n    return __AXFXAlloc(size);\n}\n\nstatic inline void DLsetdelay(')
DA = ('dl->inputs = __AXFXAlloc(size);', 'dl->inputs = AXFXAlloc(size);')
PA = ('rv->preDelayLine[i] = __AXFXAlloc(rv->preDelayTime * sizeof(f32));', 'rv->preDelayLine[i] = AXFXAlloc(rv->preDelayTime * sizeof(f32));')
MW = ('static inline void DLsetdelay(', 'static inline void Clear(void *p, u32 n) {\n    memset(p, 0, n);\n}\n\nstatic inline void DLsetdelay(')
DC = ('    memset(dl->inputs, 0, size);\n', '    Clear(dl->inputs, size);\n')
PM = ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'Clear(rv->preDelayLine[i], rv->preDelayTime * sizeof(f32));')
FW = ('static inline void DLsetdelay(', 'void ReverbHIFree(AXFX_REVHI_WORK *rv);\nstatic inline BOOL Fail(AXFX_REVHI_WORK *rv) {\n    ReverbHIFree(rv);\n    return FALSE;\n}\n\nstatic inline void DLsetdelay(')
REPL.update({
    'alloc_dl': [AW, DA], 'alloc_pre': [AW, PA], 'alloc_all': [AW, DA, PA],
    'clear_dl': [MW, DC], 'clear_pre': [MW, PM], 'clear_all': [MW, DC, PM],
    'alloc_clear_all': [AW, DA, PA, MW, DC, PM],
    'size_alloc_dl': [SW, PS1, PS2, AW, DA],
    'fail_all': [FW, ('                ReverbHIFree(rv);\n                return FALSE;\n', '                return Fail(rv);\n'), ('            ReverbHIFree(rv);\n            return FALSE;\n', '            return Fail(rv);\n')],
})

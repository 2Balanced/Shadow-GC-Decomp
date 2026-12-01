"""Wave 49 (agent s2): ReverbSTDCreate shapes tried after the colsim reading (see the unit header).
Flag variants (-inline on/all/deferred/level=8, -O4,s, -O3, -fp_contract off, no -align) were run outside
this table. Best: 95 rows (the source as it stands)."""
SCORE = ['fn_80387898']
# retail's register for each saved-register node of the CURRENT source's 1.2.5n trace
# (python tools/colsim.py -u <unit> -s fn_80387898 --want WANT --greedy 6 --neighbours)
WANT = 'v32=31,v94=30,v68=29,v57=28,v53=28,v51=27,v50=26,v47=25,v41=25,v35=23,v34=24,v33=24,v140=22,v139=22,v138=21,v48=20,v42=20,v64=19,v61=19,v49=20,v36=19'
REPL = {
    'kji': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
    ],
    'jki': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 j;\n    u8 k;\n    u8 i;\n'),
    ],
    'len_in': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 max_length) {\n    s32 length = max_length + 2;\n    s32 size = length * sizeof(f32);\n'),
        ('lens[k] + 2)',
         'lens[k])'),
        ('lens[j + 2] + 2)',
         'lens[j + 2])'),
    ],
    'len_in_kji': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 max_length) {\n    s32 length = max_length + 2;\n    s32 size = length * sizeof(f32);\n'),
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('lens[k] + 2)',
         'lens[k])'),
        ('lens[j + 2] + 2)',
         'lens[j + 2])'),
    ],
    'size_first': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size;\n    size = length * sizeof(f32);\n'),
    ],
    'p_copy': [
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = length * sizeof(f32);\n    f32 *p;\n'),
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    p = __AXFXAlloc(size);\n    dl->inputs = p;\n'),
    ],
    'p_copy_first': [
        ('    s32 size = length * sizeof(f32);\n',
         '    f32 *p;\n    s32 size = length * sizeof(f32);\n'),
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    p = __AXFXAlloc(size);\n    dl->inputs = p;\n'),
    ],
    'p_decl_init': [
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    {\n        f32 *p = __AXFXAlloc(size);\n        dl->inputs = p;\n    }\n'),
    ],
    'p_void': [
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    {\n        void *p = __AXFXAlloc(size);\n        dl->inputs = p;\n    }\n'),
    ],
    'prop_off': [
        ('int ReverbSTDCreate(AXFX_REVSTD_WORK *rv,',
         '#pragma opt_propagation off\nint ReverbSTDCreate(AXFX_REVSTD_WORK *rv,'),
    ],
    'prop_off_pc': [
        ('int ReverbSTDCreate(AXFX_REVSTD_WORK *rv,',
         '#pragma opt_propagation off\nint ReverbSTDCreate(AXFX_REVSTD_WORK *rv,'),
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    {\n        f32 *p = __AXFXAlloc(size);\n        dl->inputs = p;\n    }\n'),
    ],
    'prop_off_all': [
        ('#pragma fp_contract off\n',
         '#pragma fp_contract off\n#pragma opt_propagation off\n'),
    ],
    'setdelay_int': [
        ('static inline void DLsetdelay(AXFX_REVSTD_DELAYLINE *dl, s32 lag) {',
         'static inline int DLsetdelay(AXFX_REVSTD_DELAYLINE *dl, s32 lag) {'),
    ],
    'pc_cast': [
        ('    dl->inputs = __AXFXAlloc(size);\n',
         '    {\n        f32 *p = (f32 *)__AXFXAlloc(size);\n        dl->inputs = p;\n    }\n'),
    ],
    'lag_mul': [
        ('    dl->outPoint = dl->inPoint - lag * sizeof(f32);\n',
         '    lag *= sizeof(f32);\n    dl->outPoint = dl->inPoint - lag;\n'),
    ],
    'lag_shl': [
        ('    dl->outPoint = dl->inPoint - lag * sizeof(f32);\n',
         '    lag <<= 2;\n    dl->outPoint = dl->inPoint - lag;\n'),
    ],
    'lag_local': [
        ('    dl->outPoint = dl->inPoint - lag * sizeof(f32);\n',
         '    s32 off = lag * sizeof(f32);\n    dl->outPoint = dl->inPoint - off;\n'),
    ],
    'dl_param_walk': [
        ('    dl->outPoint = dl->inPoint - lag * sizeof(f32);\n',
         '    AXFX_REVSTD_DELAYLINE *d = dl;\n    d->outPoint = d->inPoint - lag * sizeof(f32);\n'),
    ],
    'sl': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 size, s32 length) {\n'),
        ('lens[k] + 2)',
         '(lens[k] + 2) * sizeof(f32), lens[k] + 2)'),
        ('lens[j + 2] + 2)',
         '(lens[j + 2] + 2) * sizeof(f32), lens[j + 2] + 2)'),
    ],
    'ls': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length, s32 size) {\n'),
        ('lens[k] + 2)',
         'lens[k] + 2, (lens[k] + 2) * sizeof(f32))'),
        ('lens[j + 2] + 2)',
         'lens[j + 2] + 2, (lens[j + 2] + 2) * sizeof(f32))'),
    ],
    'sl_kji': [
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 size, s32 length) {\n'),
        ('lens[k] + 2)',
         '(lens[k] + 2) * sizeof(f32), lens[k] + 2)'),
        ('lens[j + 2] + 2)',
         '(lens[j + 2] + 2) * sizeof(f32), lens[j + 2] + 2)'),
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
    ],
    'ikj': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 i;\n    u8 j;\n    u8 k;\n'),
    ],
    'kij': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 i;\n    u8 j;\n'),
    ],
    'jik': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 j;\n    u8 i;\n    u8 k;\n'),
    ],
    'nolocal': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    dl->length = length * sizeof(f32);\n    dl->inputs = __AXFXAlloc(length * sizeof(f32));\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, length * sizeof(f32));\n'),
    ],
    'split_decl': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size;\n\n    size = length * sizeof(f32);\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n'),
    ],
    'len_copy': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 max_length) {\n    s32 length = max_length;\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n'),
    ],
    'size_then_len': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 max_length) {\n    s32 size = max_length * sizeof(f32);\n    s32 length = max_length;\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n'),
    ],
    'dl_length_read': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    dl->length = length * sizeof(f32);\n    dl->inputs = __AXFXAlloc(dl->length);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, dl->length);\n'),
    ],
    'u32size': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    s32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n',
         'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {\n    u32 size = length * sizeof(f32);\n\n    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n    if (dl->inputs == NULL) {\n        return FALSE;\n    }\n    memset(dl->inputs, 0, size);\n'),
    ],
    'mulassign': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = length;\n\n    size *= sizeof(f32);\n'),
    ],
    'shlassign': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = length;\n\n    size <<= 2;\n'),
    ],
    'register': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    register s32 size = length * sizeof(f32);\n'),
    ],
    'shl': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = length << 2;\n'),
    ],
    'cast': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = (s32)(length * sizeof(f32));\n'),
    ],
    'times4': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = length * 4;\n'),
    ],
    'four_times': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    s32 size = length * sizeof(f32);\n',
         '    s32 size = sizeof(f32) * length;\n'),
    ],
    'm_unused': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 i;\n    u8 k;\n    u8 j;\n    u8 m;\n'),
    ],
    'm_used': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 i;\n    u8 k;\n    u8 j;\n    u8 m;\n'),
        ('    rv->allPassCoeff = coloration;\n',
         '    m = 0;\n    rv->allPassCoeff = coloration;\n'),
    ],
    's_used': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 i;\n    u8 k;\n    u8 j;\n    s32 m;\n'),
        ('    rv->allPassCoeff = coloration;\n',
         '    m = 0;\n    rv->allPassCoeff = coloration;\n'),
    ],
    'kji_ptrcopy': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('            rv->preDelayPtr[i] = rv->preDelayLine[i];\n',
         '            {\n                f32 *line = rv->preDelayLine[i];\n                rv->preDelayPtr[i] = line;\n            }\n'),
    ],
    'kji_ret_var': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 i;\n    u8 k;\n    u8 j;\n    int ret;\n'),
        ('    return TRUE;\n}\n\nstatic const f32 value0_3',
         '    ret = TRUE;\n    return ret;\n}\n\nstatic const f32 value0_3'),
    ],
    'kji_retcast': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('    return TRUE;\n}\n\nstatic const f32 value0_3',
         '    return (int)TRUE;\n}\n\nstatic const f32 value0_3'),
    ],
    'kji_alloc_local': [
        ('    u8 i;\n    u8 k;\n    u8 j;\n',
         '    u8 k;\n    u8 j;\n    u8 i;\n'),
        ('            rv->preDelayLine[i] = __AXFXAlloc(rv->preDelayTime * sizeof(f32));\n',
         '            rv->preDelayLine[i] = (f32 *)__AXFXAlloc((u32)rv->preDelayTime * sizeof(f32));\n'),
    ],
}

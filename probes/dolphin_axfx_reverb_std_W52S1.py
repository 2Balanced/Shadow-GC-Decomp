"""Wave 52 (agent S1): ReverbSTDCreate, coalesced inline results meant to add neighbours to the work
pointer (alloc/size/memset wrappers), plus k-j-i."""
SCORE = ['fn_80387898']
D = '    u8 i;\n    u8 k;\n    u8 j;\n'
KJI = (D, '    u8 k;\n    u8 j;\n    u8 i;\n')
AW = ('static inline void DLsetdelay(', 'static inline void *AXFXAlloc(u32 size) {\n    return __AXFXAlloc(size);\n}\n\nstatic inline void DLsetdelay(')
SW = ('static inline void DLsetdelay(', 'static inline s32 PreDelaySize(AXFX_REVSTD_WORK *rv) {\n    return rv->preDelayTime * sizeof(f32);\n}\n\nstatic inline void DLsetdelay(')
PA = ('rv->preDelayLine[i] = __AXFXAlloc(rv->preDelayTime * sizeof(f32));', 'rv->preDelayLine[i] = AXFXAlloc(rv->preDelayTime * sizeof(f32));')
DA = ('dl->inputs = __AXFXAlloc(size);', 'dl->inputs = AXFXAlloc(size);')
PS1 = ('__AXFXAlloc(rv->preDelayTime * sizeof(f32));', '__AXFXAlloc(PreDelaySize(rv));')
PS2 = ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'memset(rv->preDelayLine[i], 0, PreDelaySize(rv));')
MW = ('static inline void DLsetdelay(', 'static inline void Clear(void *p, u32 n) {\n    memset(p, 0, n);\n}\n\nstatic inline void DLsetdelay(')
PM = ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'Clear(rv->preDelayLine[i], rv->preDelayTime * sizeof(f32));')
FW = ('static inline void DLsetdelay(', 'void ReverbSTDFree(AXFX_REVSTD_WORK *rv);\nstatic inline BOOL Fail(AXFX_REVSTD_WORK *rv) {\n    ReverbSTDFree(rv);\n    return FALSE;\n}\n\nstatic inline void DLsetdelay(')
PF = ('                ReverbSTDFree(rv);\n                return FALSE;\n            }\n            memset(rv->preDelayLine', '                return Fail(rv);\n            }\n            memset(rv->preDelayLine')
REPL = {
    'alloc_pre': [AW, PA],
    'alloc_all': [AW, PA, DA],
    'alloc_pre_kji': [AW, PA, KJI],
    'size_pre': [SW, PS1, PS2],
    'size_pre_kji': [SW, PS1, PS2, KJI],
    'size_alloc_pre': [SW, PS1, PS2, AW, PA],
    'clear_pre': [MW, PM],
    'fail_pre': [FW, PF],
    'size_fail_pre': [SW, PS1, PS2, FW, PF],
}

# round 2: on top of size_pre_kji, shapes for a line's length coloured before its size
B = [SW, PS1, PS2, KJI]
DC = ('    memset(dl->inputs, 0, size);\n', '    Clear(dl->inputs, size);\n')
SZ = ('static inline void DLsetdelay(', 'static inline s32 Samples(s32 n) {\n    return n * sizeof(f32);\n}\n\nstatic inline void DLsetdelay(')
LOC = '    s32 size = length * sizeof(f32);\n'
REPL2 = {
    'b_alloc_dl': B + [AW, DA],
    'b_clear_dl': B + [MW, DC],
    'b_clear_pre': [SW, ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'Clear(rv->preDelayLine[i], PreDelaySize(rv));'), PS1, KJI, MW],
    'b_clear_both': [SW, ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'Clear(rv->preDelayLine[i], PreDelaySize(rv));'), PS1, KJI, MW, DC],
    'b_samples': B + [SZ, (LOC, '    s32 size = Samples(length);\n')],
    'b_nosize_samples': B + [SZ, (LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = Samples(length);\n    dl->inputs = __AXFXAlloc(Samples(length));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, Samples(length));')],
    'b_nosize': B + [(LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = length * sizeof(f32);\n    dl->inputs = __AXFXAlloc(length * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, length * sizeof(f32));')],
    'b_alloc_clear_dl': B + [AW, DA, MW, DC],
}
REPL.update(REPL2)

# round 3: length as a back-end temporary (CSE of max_length + 2), on top of size_pre_kji
CA = ('lens[k] + 2)', 'lens[k])')
CB = ('lens[j + 2] + 2)', 'lens[j + 2])')
REPL3 = {
    'cse2': B + [CA, CB, (LOC, '    s32 size = (length + 2) * sizeof(f32);\n'), ('DLsetdelay(dl, length >> 1);', 'DLsetdelay(dl, (length + 2) >> 1);')],
    'cse2_nosize': B + [CA, CB, (LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = (length + 2) * sizeof(f32);\n    dl->inputs = __AXFXAlloc((length + 2) * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, (length + 2) * sizeof(f32));'), ('DLsetdelay(dl, length >> 1);', 'DLsetdelay(dl, (length + 2) >> 1);')],
}
REPL = REPL3

# round 4: around cse2_nosize (3 rows: the all-pass line's length r21 for r20)
C2 = REPL3['cse2_nosize']
def sub(lst, old, new):
    return [(a, b.replace(old, new)) for a, b in lst]
REPL4 = {
    'c_plus_first': sub(C2, '(length + 2)', '(2 + length)'),
    'c_ladd': B + [CA, CB, (LOC, '    length += 2;\n'), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = length * sizeof(f32);\n    dl->inputs = __AXFXAlloc(length * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, length * sizeof(f32));')],
    'c_samples': C2 + [SZ],
    'c_u32': sub(C2, 's32 length) {\n', 'u32 length) {\n'),
    'c_int': sub(C2, 's32 length) {\n', 'int length) {\n'),
    'c_setdelay_first': C2,
}
REPL4['c_samples'] = sub(sub(C2, '(length + 2) * sizeof(f32)', 'Samples(length + 2)'), 'XX', 'XX') + [SZ]
REPL = REPL4

# round 5: declaration orders and loop counters on top of cse2_nosize
C2n = [x for x in C2 if x is not KJI]
def order(s):
    return (D, ''.join('    u8 %s;\n' % c for c in s))
REPL5 = {}
for s in ('ijk', 'ikj', 'jik', 'jki', 'kij', 'kji'):
    REPL5['o_' + s] = C2n + [order(s)]
REPL5['shared_k'] = C2n + [(D, '    u8 k;\n    u8 i;\n'), ('for (j = 0; j < 2; j++)', 'for (k = 0; k < 2; k++)'),
                  ('&rv->AP[j + i * 2], lens[j + 2])', '&rv->AP[k + i * 2], lens[k + 2])'),
                  ('DLsetdelay(&rv->AP[j + i * 2], lens[j + 2]);', 'DLsetdelay(&rv->AP[k + i * 2], lens[k + 2]);')]
REPL5['shared_k2'] = C2n + [(D, '    u8 i;\n    u8 k;\n'), ('for (j = 0; j < 2; j++)', 'for (k = 0; k < 2; k++)'),
                  ('&rv->AP[j + i * 2], lens[j + 2])', '&rv->AP[k + i * 2], lens[k + 2])'),
                  ('DLsetdelay(&rv->AP[j + i * 2], lens[j + 2]);', 'DLsetdelay(&rv->AP[k + i * 2], lens[k + 2]);')]
REPL5['c_clear_pre'] = [x for x in C2 if x is not PS2] + [MW, ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32));', 'Clear(rv->preDelayLine[i], PreDelaySize(rv));')]
REPL = REPL5

# round 6: the +2 value as an inline local or inline result (reverse-numbered expansion items)
NS = [(LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = n * sizeof(f32);\n    dl->inputs = __AXFXAlloc(n * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, n * sizeof(f32));'), ('DLsetdelay(dl, length >> 1);', 'DLsetdelay(dl, n >> 1);')]
A2 = ('static inline void DLsetdelay(', 'static inline s32 Add2(s32 n) {\n    return n + 2;\n}\n\nstatic inline void DLsetdelay(')
REPL6 = {
    'loc_n': B + [CA, CB, (LOC, '    s32 n = length + 2;\n')] + NS[1:],
    'arg_inl': B + [A2, ('lens[k] + 2)', 'Add2(lens[k]))'), ('lens[j + 2] + 2)', 'Add2(lens[j + 2]))'), (LOC, '')] + [(a, b.replace('n * ', 'length * ').replace('n >> 1', 'length >> 1')) for a, b in NS[1:]],
    'in_inl': B + [A2, CA, CB, (LOC, '    s32 n = Add2(length);\n')] + NS[1:],
}
REPL = REPL6

# round 7: one optimizer pragma around ReverbSTDCreate on top of cse2_nosize and c_ladd
FN = 'int ReverbSTDCreate(AXFX_REVSTD_WORK *rv,'
REPL7 = {}
for base in ('cse2_nosize', 'c_ladd'):
    src = REPL3['cse2_nosize'] if base == 'cse2_nosize' else REPL4['c_ladd']
    for p in ('opt_lifetimes', 'opt_propagation', 'opt_common_subs', 'opt_loop_invariants', 'opt_dead_assignments', 'opt_strength_reduction'):
        REPL7[base + '_' + p] = src + [(FN, '#pragma %s off\n' % p + FN)]
REPL = REPL7

# round 8: the +2 value in a declared local of ReverbSTDCreate (split webs keep the first web's index)
PF2 = [(LOC, ''), ('    dl->length = size;\n    dl->inputs = __AXFXAlloc(size);\n', '    dl->length = length * sizeof(f32);\n    dl->inputs = __AXFXAlloc(length * sizeof(f32));\n'), ('memset(dl->inputs, 0, size);', 'memset(dl->inputs, 0, length * sizeof(f32));')]
CL = ('            if (!DLcreate(&rv->C[k + i * 2], lens[k] + 2)) {', '            len = lens[k] + 2;\n            if (!DLcreate(&rv->C[k + i * 2], len)) {')
AL = ('            if (!DLcreate(&rv->AP[j + i * 2], lens[j + 2] + 2)) {', '            len = lens[j + 2] + 2;\n            if (!DLcreate(&rv->AP[j + i * 2], len)) {')
REPL8 = {
    'len_both': [SW, PS1, PS2, (D, '    u8 k;\n    u8 j;\n    u8 i;\n    s32 len;\n'), CL, AL] + PF2,
    'len_both_first': [SW, PS1, PS2, (D, '    s32 len;\n    u8 k;\n    u8 j;\n    u8 i;\n'), CL, AL] + PF2,
    'len_ap': [SW, PS1, PS2, (D, '    u8 k;\n    u8 j;\n    u8 i;\n    s32 len;\n'), AL] + PF2,
    'len_ap_cse': [SW, PS1, PS2, KJI, (D, '    u8 k;\n    u8 j;\n    u8 i;\n    s32 len;\n'), CA, ('            if (!DLcreate(&rv->AP[j + i * 2], lens[j + 2] + 2)) {', '            len = lens[j + 2];\n            if (!DLcreate(&rv->AP[j + i * 2], len)) {')] + [x for x in REPL3['cse2_nosize'] if x not in B and x not in (CA, CB)],
}
REPL8['len_ap_cse'] = [SW, PS1, PS2, (D, '    u8 k;\n    u8 j;\n    u8 i;\n    s32 len;\n'), CA, ('            if (!DLcreate(&rv->AP[j + i * 2], lens[j + 2] + 2)) {', '            len = lens[j + 2];\n            if (!DLcreate(&rv->AP[j + i * 2], len)) {')] + [x for x in REPL3['cse2_nosize'] if x not in B and x not in (CA, CB)]
REPL = REPL8

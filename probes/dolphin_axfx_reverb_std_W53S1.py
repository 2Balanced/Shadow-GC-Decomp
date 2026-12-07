"""Wave 53 (agent S1): the +2 as the inline's argument (parameter numbering puts the later expansion lower)."""
SCORE = ['fn_80387898']
BODY = '''
    dl->length = (length + 2) * sizeof(f32);
    dl->inputs = __AXFXAlloc((length + 2) * sizeof(f32));
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, (length + 2) * sizeof(f32));
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, (length + 2) >> 1);'''
B1 = '''
    dl->length = length * sizeof(f32);
    dl->inputs = __AXFXAlloc(length * sizeof(f32));
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, length * sizeof(f32));
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);'''
B2 = '''
    s32 size = length * sizeof(f32);
    dl->length = size;
    dl->inputs = __AXFXAlloc(size);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, size);
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);'''
C = [('DLcreate(&rv->C[k + i * 2], lens[k])', 'DLcreate(&rv->C[k + i * 2], lens[k] + 2)'),
     ('DLcreate(&rv->AP[j + i * 2], lens[j + 2])', 'DLcreate(&rv->AP[j + i * 2], lens[j + 2] + 2)')]
REPL = {'argp2': [(BODY, B1)] + C, 'argp2_size': [(BODY, B2)] + C}
SIG = 'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length) {'
B3 = '''
    dl->length = size;
    dl->inputs = __AXFXAlloc(size);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, size);
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);'''
for nm, sig, ca, cb in (
        ('ls', 'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 length, s32 size) {', 'lens[k] + 2, (lens[k] + 2) * 4', 'lens[j + 2] + 2, (lens[j + 2] + 2) * 4'),
        ('sl', 'static inline BOOL DLcreate(AXFX_REVSTD_DELAYLINE *dl, s32 size, s32 length) {', '(lens[k] + 2) * 4, lens[k] + 2', '(lens[j + 2] + 2) * 4, lens[j + 2] + 2')):
    REPL[nm] = [(BODY, B3), (SIG, sig), ('DLcreate(&rv->C[k + i * 2], lens[k])', 'DLcreate(&rv->C[k + i * 2], %s)' % ca),
                ('DLcreate(&rv->AP[j + i * 2], lens[j + 2])', 'DLcreate(&rv->AP[j + i * 2], %s)' % cb)]
# nested inline: DLcreate(dl, length) -> DLcreate2(dl, length, length * 4)
NEST = '''static inline BOOL DLcreate2(AXFX_REVSTD_DELAYLINE *dl, s32 length, s32 size) {
    dl->length = size;
    dl->inputs = __AXFXAlloc(size);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, size);
    dl->lastOutput = 0.0f;
    DLsetdelay(dl, length >> 1);
    dl->inPoint = 0;
    dl->outPoint = 0;
    return TRUE;
}

'''
REPL['nest_ls'] = [(SIG, NEST + SIG), (BODY + '\n    dl->inPoint = 0;\n    dl->outPoint = 0;\n    return TRUE;', '\n    return DLcreate2(dl, length, length * sizeof(f32));')] + C
REPL['nest_sl'] = [(SIG, NEST.replace('s32 length, s32 size', 's32 size, s32 length') + SIG), (BODY + '\n    dl->inPoint = 0;\n    dl->outPoint = 0;\n    return TRUE;', '\n    return DLcreate2(dl, length * sizeof(f32), length);')] + C
REPL['nest_ls_in'] = [(SIG, NEST + SIG), (BODY + '\n    dl->inPoint = 0;\n    dl->outPoint = 0;\n    return TRUE;', '\n    return DLcreate2(dl, length + 2, (length + 2) * sizeof(f32));')]
REPL['nest_sl_in'] = [(SIG, NEST.replace('s32 length, s32 size', 's32 size, s32 length') + SIG), (BODY + '\n    dl->inPoint = 0;\n    dl->outPoint = 0;\n    return TRUE;', '\n    return DLcreate2(dl, (length + 2) * sizeof(f32), length + 2);')]
PAD = 'static inline s32 Lpad(s32 x) {\n    return x + 2;\n}\n\n' + SIG
CA = 'DLcreate(&rv->C[k + i * 2], lens[k])'
CB = 'DLcreate(&rv->AP[j + i * 2], lens[j + 2])'
def a2(ca, cb, extra=()):
    return [(BODY, B1), (CA, 'DLcreate(&rv->C[k + i * 2], %s)' % ca), (CB, 'DLcreate(&rv->AP[j + i * 2], %s)' % cb)] + list(extra)
REPL['pad_both'] = a2('Lpad(lens[k])', 'Lpad(lens[j + 2])', [(SIG, PAD)])
REPL['pad_comb'] = a2('Lpad(lens[k])', 'lens[j + 2] + 2', [(SIG, PAD)])
REPL['pad_ap'] = a2('lens[k] + 2', 'Lpad(lens[j + 2])', [(SIG, PAD)])
REPL['cast_comb'] = a2('(s32)(lens[k] + 2)', 'lens[j + 2] + 2')
REPL['rev_comb'] = a2('2 + lens[k]', 'lens[j + 2] + 2')
REPL['u32_comb'] = a2('lens[k] + 2u', 'lens[j + 2] + 2')
REPL['ptr'] = a2('*(lens + k) + 2', 'lens[j + 2] + 2')
PADP = 'static inline s32 Lpad(const s32 *p) {\n    return *p + 2;\n}\n\n' + SIG
REPL['padp_comb'] = a2('Lpad(&lens[k])', 'lens[j + 2] + 2', [(SIG, PADP)])
REPL['pad_comb_nosd'] = a2('Lpad(lens[k])', 'lens[j + 2] + 2', [(SIG, PAD), ('            DLsetdelay(&rv->C[k + i * 2], lens[k]);\n', '            rv->C[k + i * 2].outPoint = rv->C[k + i * 2].inPoint - lens[k] * sizeof(f32);\n            while (rv->C[k + i * 2].outPoint < 0) {\n                rv->C[k + i * 2].outPoint += rv->C[k + i * 2].length;\n            }\n')])
REPL['pad_comb_nopd'] = a2('Lpad(lens[k])', 'lens[j + 2] + 2', [(SIG, PAD), ('PreDelaySize(rv)', 'rv->preDelayTime * sizeof(f32)'), ('PreDelaySize(rv)', 'rv->preDelayTime * sizeof(f32)')])
REPL['a2_nopd'] = a2('lens[k] + 2', 'lens[j + 2] + 2', [('PreDelaySize(rv)', 'rv->preDelayTime * sizeof(f32)'), ('PreDelaySize(rv)', 'rv->preDelayTime * sizeof(f32)')])
REPL['padp_both'] = a2('Lpad(&lens[k])', 'Lpad(&lens[j + 2])', [(SIG, PADP)])
REPL['padp_both2'] = a2('Lpad(lens + k)', 'Lpad(lens + j + 2)', [(SIG, PADP)])
REPL['padp_ap'] = a2('lens[k] + 2', 'Lpad(&lens[j + 2])', [(SIG, PADP)])

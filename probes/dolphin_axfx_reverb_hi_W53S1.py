"""Wave 53 (agent S1): reverb_std's wave 53 form (the +2 in a const-pointer inline result) on reverb_hi."""
SCORE = ['fn_80386990']
SIG = 'static inline BOOL DLcreate(AXFX_REVHI_DELAYLINE *dl, s32 length) {'
LL = 'static inline s32 LineLength(const s32 *len) {\n    return *len + 2;\n}\n\n' + SIG
BS = '''    s32 size = length * sizeof(f32);

    dl->length = size;
    dl->inputs = __AXFXAlloc(size);
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, size);'''
BN = '''    dl->length = length * sizeof(f32);
    dl->inputs = __AXFXAlloc(length * sizeof(f32));
    if (dl->inputs == NULL) {
        return FALSE;
    }
    memset(dl->inputs, 0, length * sizeof(f32));'''
CALLS = [('lens[k] + 2)', 'LineLength(&lens[k]))'), ('lens[k + 3] + 2)', 'LineLength(&lens[k + 3]))'), ('lens[i + 5] + 2)', 'LineLength(&lens[i + 5]))')]
PD = 'static inline s32 PreDelaySize(AXFX_REVHI_WORK *rv) {\n    return rv->preDelayTime * sizeof(f32);\n}\n\n' + SIG
PDR = [(SIG, PD), ('__AXFXAlloc(rv->preDelayTime * sizeof(f32))', '__AXFXAlloc(PreDelaySize(rv))'), ('memset(rv->preDelayLine[i], 0, rv->preDelayTime * sizeof(f32))', 'memset(rv->preDelayLine[i], 0, PreDelaySize(rv))')]
KI = ('    u8 i;\n    u8 k;\n', '    u8 k;\n    u8 i;\n')
REPL = {}
import itertools
for a, b, c, d in itertools.product((0, 1), repeat=4):
    nm = 'll' + ('_nosize' if a else '') + ('_pd' if b else '') + ('_ki' if c else '') + ('_val' if d else '')
    r = [(SIG, LL)] + (CALLS if not d else [(x, y.replace('LineLength(&', 'Lv(').replace(']))', ']))')) for x, y in CALLS])
    if d:
        r[0] = (SIG, LL)  # keep pointer inline too unused? no: use value form
        r[0] = (SIG, 'static inline s32 Lv(s32 len) {\n    return len + 2;\n}\n\n' + SIG)
    if a: r.append((BS, BN))
    if b: r += PDR
    if c: r.append(KI)
    REPL[nm] = r

"""Wave 56 (C3): fn_803C4ADC (stereo decoder): declaration orders of the histories and the
new samples (which history copies GC/2.7 colours alike by chance)."""
import itertools
SCORE = ["fn_803C4ADC"]
DL = """    s32 nblk;
    s32 i;
    s32 j;
    s32 s2L;
    s32 s1L;
    s32 s2R;
    s32 s1R;
    s32 scaleL;
    s32 scaleR;
    s32 dL;
    s32 dR;
    s32 v1L;
    s32 v1R;
    s32 v2L;
    s32 v2R;

    nblk = nsmpl / 2;
    s1L = histL[0];
    s2L = histL[1];
    s1R = histR[0];
    s2R = histR[1];
    for (i = 0; i < nblk; i++) {
        scaleL = *(s16 *)src;
        if (scaleL & 0x8000) {
            return i * 2;
        }
        scaleL = (s16)(((scaleL ^ *key) & 0x1FFF) + 1);
        *key = *key * mul + add;
        *key &= 0x7FFF;
        scaleR = *(s16 *)(src + 0x12);
"""
HIST = ["s2L", "s1L", "s2R", "s1R"]
VS = ["v1L", "v1R", "v2L", "v2R"]
REPL = {}
for hp in itertools.permutations(HIST):
    for vp in itertools.permutations(VS):
        d = DL
        old = "    s32 s2L;\n    s32 s1L;\n    s32 s2R;\n    s32 s1R;\n"
        d = d.replace(old, "".join("    s32 %s;\n" % h for h in hp), 1)
        oldv = "    s32 v1L;\n    s32 v1R;\n    s32 v2L;\n    s32 v2R;\n"
        d = d.replace(oldv, "".join("    s32 %s;\n" % h for h in vp), 1)
        REPL["".join(h[1] + h[2].lower() for h in hp) + "_" + "".join(v[1] + v[2].lower() for v in vp)] = [(DL, d)]

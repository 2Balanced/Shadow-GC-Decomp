"""Wave 53 (C3): the stereo decoders under opt_lifetimes / opt_propagation off."""
SCORE = ["fn_803C4ADC", "fn_803C4D3C"]
A1 = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {"
A2 = "s32 fn_803C4D3C(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {"
A3 = "s32 fn_803C502C(s8 *src, s32 nblk"
def P(a, b, *names):
    return [(a, "".join("#pragma %s off\n" % n for n in names) + a), (b, "".join("#pragma %s reset\n" % n for n in names) + b)]
REPL = {}
for nm, names in [("lo", ("opt_lifetimes",)), ("po", ("opt_propagation",)), ("lopo", ("opt_lifetimes", "opt_propagation"))]:
    REPL["a_" + nm] = P(A1, A2, *names)
    REPL["b_" + nm] = P(A2, A3, *names)

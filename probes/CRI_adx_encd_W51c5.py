"""Wave 51 (C5): adx_encd, fn_803BE848's first 16-bit put: the chunk pointer load ahead of the lha."""
SCORE = ["fn_803BE848", "fn_803BEA78", "fn_803BEF54", "fn_803BF188"]
NL = chr(10)
S = "        *(s16 *)ck.data = *(s16 *)v;"
REPL = {
 "base": [],
 "dptr": [(S, "        s16 *d = (s16 *)ck.data;" + NL + "        *d = *(s16 *)v;")],
 "sptr": [(S, "        s16 *s = (s16 *)v;" + NL + "        *(s16 *)ck.data = *s;")],
 "arr": [(S, "        ((s16 *)ck.data)[0] = ((s16 *)v)[0];")],
 "u16": [(S, "        *(u16 *)ck.data = *(u16 *)v;")],
 "u16p": [("static void adxenc_put16(SJ sj, void *v) {", "static void adxenc_put16(SJ sj, u16 *v) {"), (S, "        *(u16 *)ck.data = *v;")],
 "s16p": [("static void adxenc_put16(SJ sj, void *v) {", "static void adxenc_put16(SJ sj, s16 *v) {"), (S, "        *(s16 *)ck.data = *v;"), ("adxenc_put16(sjo, &w);", "adxenc_put16(sjo, (s16 *)&w);")],
}

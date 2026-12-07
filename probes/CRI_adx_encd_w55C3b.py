"""Wave 55 (C3): fn_803BEA78 with &enc->sji and the predictor in locals, then inline levers."""
SCORE = ["fn_803BEA78"]
D = "    s16 *buf[2];\n    s32 n;\n    s32 i;\n\n    do {\n"
CALL = "        if (adxenc_read(enc, enc->sji, buf, n) == 0) {\n"
PL = """                fn_803BF188(enc, i);
                enc->f290[i] = enc->pred[i]->scale;
                enc->f298[i] = enc->pred[i]->rscale;
                enc->f88[i] = enc->pred[i]->next->f08;
                enc->f8c[i] = enc->pred[i]->next->f0a;
"""
PL2 = """                fn_803BF188(enc, i);
                pred = enc->pred[i];
                next = pred->next;
                enc->f290[i] = pred->scale;
                enc->f298[i] = pred->rscale;
                enc->f88[i] = next->f08;
                enc->f8c[i] = next->f0a;
"""
REPL = {}
DS = {
 "a": "    s16 *buf[2];\n    s32 n;\n    s32 i;\n    SJ *sji = enc->sji;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n\n    do {\n",
 "b": "    s16 *buf[2];\n    SJ *sji = enc->sji;\n    s32 n;\n    s32 i;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n\n    do {\n",
 "c": "    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *pred;\n    AdxEncPred *next;\n    SJ *sji = enc->sji;\n\n    do {\n",
}
for k, v in DS.items():
    REPL[k] = [(D, v), (CALL, CALL.replace("enc->sji", "sji")), (PL, PL2)]
import itertools
FN0 = "s32 fn_803BEA78(AdxEncObj *enc) {\n"
BODY = """    n = enc->f3c - enc->f30;
    if (enc->f44 < n) {
        n = enc->f44;
    }
    buf[0] = enc->f90[0];
    buf[1] = enc->f90[1];
    if (adxenc_read(enc, SJI, buf, n) == 0) {
        n = 0;
    } else {
        if (n < enc->f44) {
            for (i = 0; i < enc->nch; i++) {
                if (buf[i] != NULL) {
                    memset(buf[i] + n, 0, (enc->f44 - n) * 2);
                }
            }
        }
        enc->f30 += enc->f44;
        for (i = 0; i < enc->nch; i++) {
            fn_803BF188(enc, i);
            pred = enc->pred[i];
            next = pred->next;
            enc->f290[i] = pred->scale;
            enc->f298[i] = pred->rscale;
            enc->f88[i] = next->f08;
            enc->f8c[i] = next->f0a;
            fn_803BEF54(enc, i);
        }
        n = enc->f44;
    }
    return n;
}

"""
ORIG_FN_START = "s32 fn_803BEA78(AdxEncObj *enc) {\n    s32 total = 0;\n    SJ sjo = enc->sjo;\n    s16 *buf[2];\n    s32 n;\n    s32 i;\n\n    do {\n"
ORIG_MID_A = "        n = enc->f3c - enc->f30;\n"
ORIG_MID_B = "            n = enc->f44;\n        }\n        if (n == 0) {\n"
LOCN = ["n", "i", "pred", "next", "buf"]
TY = {"n": "s32 n", "i": "s32 i", "pred": "AdxEncPred *pred", "next": "AdxEncPred *next", "buf": "s16 *buf[2]"}
import re as _re
def mk(order, sjiform, fnsji):
    dl = "".join("    %s;\n" % TY[v] for v in order)
    head = "static inline s32 adxenc_block(AdxEncObj *enc%s) {\n" % (", SJ *sji" if sjiform == "p" else "")
    body = BODY.replace("SJI", "sji" if sjiform == "p" else "enc->sji")
    inl = head + dl + "\n" + body
    fdecl = "    s32 total = 0;\n    SJ sjo = enc->sjo;\n" + ("    SJ *sji = enc->sji;\n" if fnsji else "") + "    s32 n;\n\n    do {\n"
    call = "        n = adxenc_block(enc%s);\n" % (", sji" if sjiform == "p" and fnsji else (", enc->sji" if sjiform == "p" else ""))
    return inl, fdecl, call
# whole-function replacement through REPL on the original text
_src = open(__import__("os").path.join(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))), "src", "CRI", "adx_encd.c"), encoding="utf-8").read().replace("\r\n", "\n") if "__file__" in dir() else None
_a = _src.index(FN0)
_b = _src.index("\n}\n", _a) + 3
OFN = _src[_a:_b]
LOOP = """    do {
        if (sjo->vtbl->f24(sjo, 0) / 18 / enc->nch <= 0) {
            break;
        }
CALLN        if (n == 0) {
            break;
        }
        total += fn_803BED14(enc);
    } while (enc->f30 < enc->f3c);
    return total;
}
"""
orders = {"o1": ["n", "i", "pred", "next", "buf"], "o2": ["buf", "n", "i", "next", "pred"], "o3": ["buf", "next", "pred", "i", "n"],
          "o4": ["buf", "pred", "next", "n", "i"], "o5": ["n", "buf", "i", "pred", "next"], "o6": ["buf", "i", "n", "pred", "next"]}
for ok, order in orders.items():
    for sk, (sf, fs) in {"e": ("e", False), "p": ("p", True), "q": ("p", False)}.items():
        inl, fdecl, call = mk(order, sf, fs)
        fn = FN0 + fdecl[:-len("\n    do {\n")] + "\n\n" + LOOP.replace("CALLN", call)
        REPL[ok + sk] = [(OFN, inl + fn)]
TY["sji"] = "SJ *sji"
for ok, order in orders.items():
    for pos in range(0, 6):
        o2 = list(order)
        o2.insert(pos, "sji")
        dl = "".join("    %s;\n" % TY[v] for v in o2)
        inl = "static inline s32 adxenc_block(AdxEncObj *enc) {\n" + dl + "\n    sji = enc->sji;\n" + BODY.replace("SJI", "sji")
        fn = FN0 + "    s32 total = 0;\n    SJ sjo = enc->sjo;\n    s32 n;\n\n" + LOOP.replace("CALLN", "        n = adxenc_block(enc);\n")
        REPL["L%s_%d" % (ok, pos)] = [(OFN, inl + fn)]

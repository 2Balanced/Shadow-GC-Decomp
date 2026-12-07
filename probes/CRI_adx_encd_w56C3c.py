"""Wave 56 (C3): fn_803BEA78 on the w56C3 w2d_b2 form (kept &enc->sji, predictor locals, buf
stores ahead of the clamp): declaration orders and where the kept sji lives."""
import os, importlib.util, itertools
SCORE = ["fn_803BEA78"]
_sp = importlib.util.spec_from_file_location("w56", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_encd_w56C3.py"))
_w = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_w)
BASE = _w.REPL["w2d_b2"]
IL = "    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n\n    sji = (SJ *)sji;\n"
FL = "    s32 total = 0;\n    SJ sjo = enc->sjo;\n    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *next;\n    AdxEncPred *pred;\n"
CALL = "        if (adxenc_read(enc, enc->sji, buf, n) == 0) {\n"
REPL = {"base": BASE}
ILS = {"i0": IL,
       "i1": "    SjChunk ck;\n    s32 i;\n    s32 m = 0;\n\n    sji = (SJ *)sji;\n",
       "i2": "    s32 m = 0;\n    s32 i;\n    SjChunk ck;\n\n    sji = (SJ *)sji;\n",
       "i3": "    s32 i;\n    s32 m = 0;\n    SjChunk ck;\n\n    sji = (SJ *)sji;\n",
       "i4": "    SjChunk ck;\n    s32 m;\n    s32 i;\n\n    sji = (SJ *)sji;\n    m = 0;\n"}
TY = {"total": "s32 total = 0", "sjo": "SJ sjo = enc->sjo", "buf": "s16 *buf[2]", "n": "s32 n", "i": "s32 i",
      "next": "AdxEncPred *next", "pred": "AdxEncPred *pred"}
for ik, il in ILS.items():
    REPL[ik] = BASE + [(IL, il)]
for perm in itertools.permutations(["n", "i", "pred", "next"]):
    order = ["total", "sjo", "buf"] + list(perm)
    REPL["f_" + "".join(v[0] for v in perm)] = BASE + [(FL, "".join("    %s;\n" % TY[v] for v in order))]
# the kept sji as a caller local
for pos in range(0, 8):
    order = ["total", "sjo", "buf", "n", "i", "next", "pred"]
    o2 = list(order)
    o2.insert(pos, "sjl")
    TY2 = dict(TY, sjl="SJ *sji = enc->sji")
    fl = "".join("    %s;\n" % TY2[v] for v in o2)
    REPL["c%d" % pos] = BASE + [(FL, fl), (CALL, CALL.replace("enc->sji", "sji"))]
    REPL["c%dn" % pos] = BASE + [(FL, fl), (CALL, CALL.replace("enc->sji", "sji")), (IL, IL.replace("    sji = (SJ *)sji;\n", ""))]

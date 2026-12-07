"""Wave 56 (C3): fn_803BEA78 on the GetHist + opt_common_subs off form (w56C3e g_p2): every
declaration order of the function's register locals, and the inline's m/i order."""
import os, importlib.util, itertools
SCORE = ["fn_803BEA78"]
def _load(n):
    sp = importlib.util.spec_from_file_location(n, os.path.join(os.path.dirname(os.path.abspath(__file__)), n + ".py"))
    m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
_e = _load("CRI_adx_encd_w56C3e")
BASE = _e.REPL["g_p2"]
FL = "    s32 total = 0;\n    SJ sjo = enc->sjo;\n    s16 *buf[2];\n    s32 n;\n    s32 i;\n    AdxEncPred *next;\n    AdxEncPred *pred;\n"
IL = "    SjChunk ck;\n    s32 m = 0;\n    s32 i;\n\n    sji = (SJ *)sji;\n"
IL2 = "    SjChunk ck;\n    s32 i;\n    s32 m = 0;\n\n    sji = (SJ *)sji;\n"
TY = {"t": "s32 total = 0", "s": "SJ sjo = enc->sjo", "n": "s32 n", "i": "s32 i", "x": "AdxEncPred *next", "p": "AdxEncPred *pred"}
REPL = {}
for perm in itertools.permutations("tsnixp"):
    fl = "".join("    %s;\n" % TY[v] for v in perm[:2]) + "    s16 *buf[2];\n" + "".join("    %s;\n" % TY[v] for v in perm[2:])
    k = "".join(perm)
    REPL[k] = BASE + [(FL, fl)]
    REPL[k + "_m"] = BASE + [(FL, fl), (IL, IL2)]

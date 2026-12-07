"""Wave 56 (C3): fn_803C4ADC: the coefficients widened into s32 locals (so the extended values are
declared locals, not the optimizer's temporaries), with declaration places and pragmas."""
import os, importlib.util
SCORE = ["fn_803C4ADC"]
_sp = importlib.util.spec_from_file_location("a", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_adx_adpcm_w56C3.py"))
_a = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_a)
FN = "s32 fn_803C4ADC(s8 *src, s32 nsmpl, s16 *dstL, s16 *histL, s16 *dstR, s16 *histR, s16 k0, s16 k1,\n                s16 *key, s16 mul, s16 add) {\n"
END = "    histR[1] = s2R;\n    return nsmpl;\n}\n\ns32 fn_803C4D3C"
BODY_A = "    s32 nblk;\n"
INIT = "    nblk = nsmpl / 2;\n"
LOOPK = [("((k0 * s1L + k1 * s2L) >> 12)", "((c0 * s1L + c1 * s2L) >> 12)"),
         ("((k0 * s1R + k1 * s2R) >> 12)", "((c0 * s1R + c1 * s2R) >> 12)"),
         ("((k0 * v1L + k1 * s1L) >> 12)", "((c0 * v1L + c1 * s1L) >> 12)"),
         ("((k0 * v1R + k1 * s1R) >> 12)", "((c0 * v1R + c1 * s1R) >> 12)")]
def mk(declpos, initpos, prag, order):
    r = []
    decl = "".join("    s32 %s;\n" % v for v in order)
    if declpos == "top":
        r.append((FN + BODY_A, FN + decl + BODY_A))
    else:
        r.append((FN + BODY_A + "    s32 i;\n    s32 j;\n", FN + BODY_A + "    s32 i;\n    s32 j;\n" + decl))
    ini = "".join("    %s = %s;\n" % (v, "k0" if v == "c0" else "k1") for v in order)
    if initpos == "first":
        r.append(("    nblk = nsmpl / 2;\n    s1L = histL[0];", ini + "    nblk = nsmpl / 2;\n    s1L = histL[0];"))
    else:
        r.append(("    s2R = histR[1];\n    for (i = 0; i < nblk; i++) {\n        scaleL", "    s2R = histR[1];\n" + ini + "    for (i = 0; i < nblk; i++) {\n        scaleL"))
    r += LOOPK
    if prag:
        r.append((FN, "#pragma %s off\n" % prag + FN))
        r.append((END, END.replace("}\n\ns32 fn_803C4D3C", "}\n#pragma %s reset\n\ns32 fn_803C4D3C" % prag)))
    return r
REPL = {}
for bk in ("base", "v1"):
    pre = [] if bk == "base" else _a.REPL["1r1l2r2l_1r1l2l2r"]
    for dp in ("top", "mid"):
        for ip in ("first", "loop"):
            for pr in ("", "opt_propagation", "opt_lifetimes"):
                for oi, order in enumerate((["c0", "c1"], ["c1", "c0"])):
                    REPL["%s_%s_%s_%s_%d" % (bk, dp, ip, pr or "np", oi)] = pre + mk(dp, ip, pr, order)
LASTD = "    s32 v2L;\n    s32 v2R;\n\n    nblk = nsmpl / 2;\n"
def mk2(pre, order, prag, lastd):
    r = list(pre)
    decl = "".join("    s32 %s;\n" % v for v in order)
    r.append((lastd, lastd.replace("\n\n    nblk", "\n" + decl + "\n    nblk", 1)))
    ini = "".join("    %s = %s;\n" % (v, "k0" if v == "c0" else "k1") for v in order)
    r.append(("    nblk = nsmpl / 2;\n    s1L = histL[0];", ini + "    nblk = nsmpl / 2;\n    s1L = histL[0];"))
    r += LOOPK
    if prag:
        r.append((FN, "#pragma %s off\n" % prag + FN))
        r.append((END, END.replace("}\n\ns32 fn_803C4D3C", "}\n#pragma %s reset\n\ns32 fn_803C4D3C" % prag)))
    return r
for bk in ("base", "v1"):
    pre = [] if bk == "base" else _a.REPL["1r1l2r2l_1r1l2l2r"]
    lastd = LASTD if bk == "base" else "    s32 v2L;\n    s32 v2R;\n\n    nblk = nsmpl / 2;\n"
    for pr in ("", "opt_propagation"):
        for oi, order in enumerate((["c0", "c1"], ["c1", "c0"])):
            REPL["L%s_%s_%d" % (bk, pr or "np", oi)] = mk2(pre, order, pr, lastd)

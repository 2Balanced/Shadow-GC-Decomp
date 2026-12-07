"""Wave 53 (R4): fn_80444088. colsim (want dst r31, src/srcData r27, dstData r29, size r28,
count r30) chains to 0 wrong with dst renumbered above the size (v41) and dstData just after
the size: dst and dstData as locals of an expansion numbered after CreateValues' size."""
SCORE = ["fn_80444088"]
OLD = """void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {
    u32 count;
    R1DMorphAtomicData *dstData;
    const R1DMorphAtomicData *srcData;
    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);
            dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);
            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {
                if (srcData->m_values != NULL) {
                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = srcData->m_renderCallBack;
        }
    }
    return dst;
}"""
TAIL = """            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {
                if (srcData->m_values != NULL) {
                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = srcData->m_renderCallBack;
"""
def helper(params, pre, call, decl_in_outer):
    h = "static inline void R1DMorphAtomicCopyTail(%s) {\n%s%s}\n" % (params, pre, TAIL)
    outer = """void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {
    u32 count;
%s    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
%s        }
    }
    return dst;
}""" % (decl_in_outer, call)
    return h + outer
REPL = {"cur": []}
# A: helper takes dst, srcData, count; dstData local in helper
REPL["A"] = [(OLD, helper("R1Atomic *dst, const R1DMorphAtomicData *srcData, u32 count",
    "    R1DMorphAtomicData *dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
    "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            R1DMorphAtomicCopyTail(dst, srcData, count);\n",
    "    const R1DMorphAtomicData *srcData;\n"))]
# B: helper takes dst, src, count; both data locals in helper
REPL["B"] = [(OLD, helper("R1Atomic *dst, const R1Atomic *src, u32 count",
    "    const R1DMorphAtomicData *srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n    R1DMorphAtomicData *dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
    "            R1DMorphAtomicCopyTail(dst, src, count);\n", ""))]
# C: helper takes srcData, dst; count by value last
REPL["C"] = [(OLD, helper("const R1DMorphAtomicData *srcData, R1Atomic *dst, u32 count",
    "    R1DMorphAtomicData *dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
    "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            R1DMorphAtomicCopyTail(srcData, dst, count);\n",
    "    const R1DMorphAtomicData *srcData;\n"))]
# D: helper takes count first
REPL["D"] = [(OLD, helper("u32 count, const R1DMorphAtomicData *srcData, R1Atomic *dst",
    "    R1DMorphAtomicData *dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
    "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            R1DMorphAtomicCopyTail(count, srcData, dst);\n",
    "    const R1DMorphAtomicData *srcData;\n"))]
# E: helper gets dst and dstData computed in helper, srcData via src computed in outer before
REPL["E"] = [(OLD, helper("R1Atomic *dst, u32 count, const R1DMorphAtomicData *srcData",
    "    R1DMorphAtomicData *dstData;\n    dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n",
    "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n            R1DMorphAtomicCopyTail(dst, count, srcData);\n",
    "    const R1DMorphAtomicData *srcData;\n"))]

def tail2(sig, pre, call, outer_decl, ret_in_tail):
    body = TAIL.replace("            ", "    ", ).replace("                ", "        ")
    h = "static inline %s R1DMorphAtomicCopyTail(%s) {\n%s%s%s}\n" % (
        "R1Atomic *" if ret_in_tail else "void", sig, pre, TAIL, "    return dst;\n" if ret_in_tail else "")
    outer = """void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {
    u32 count;
%s    if (src->m_geometry != NULL) {
        count = fn_80443A54(src->m_geometry);
        if (count != 0) {
%s        }
    }
    return dst;
}""" % (outer_decl, call)
    return h + outer
SD = "            srcData = (const R1DMorphAtomicData *)((const u8 *)src + lbl_805F1430);\n"
OD = "    const R1DMorphAtomicData *srcData;\n"
DD = "    dstData = (R1DMorphAtomicData *)((u8 *)dst + lbl_805F1430);\n"
for name, sig, pre in [
    ("F1", "R1Atomic *dstIn, const R1DMorphAtomicData *srcData, u32 countIn",
     "    R1DMorphAtomicData *dstData;\n    R1Atomic *dst;\n    u32 count;\n    dst = dstIn;\n    count = countIn;\n" + DD),
    ("F2", "R1Atomic *dstIn, const R1DMorphAtomicData *srcData, u32 count",
     "    R1DMorphAtomicData *dstData;\n    R1Atomic *dst;\n    dst = dstIn;\n" + DD),
    ("F3", "R1Atomic *dst, const R1DMorphAtomicData *srcData, u32 count",
     "    R1DMorphAtomicData *dstData;\n    dst = (R1Atomic *)dst;\n" + DD),
    ("F4", "R1Atomic *dst, const R1DMorphAtomicData *srcData, u32 count",
     "    R1DMorphAtomicData *dstData;\n    dst = (R1Atomic *)dst;\n    count = (u32)count;\n" + DD),
    ("F5", "const R1DMorphAtomicData *srcData, R1Atomic *dst, u32 count",
     "    R1DMorphAtomicData *dstData;\n    count = (u32)count;\n" + DD),
    ("F6", "const R1DMorphAtomicData *srcData, R1Atomic *dstIn, u32 countIn",
     "    R1DMorphAtomicData *dstData = (R1DMorphAtomicData *)((u8 *)dstIn + lbl_805F1430);\n    R1Atomic *dst = dstIn;\n    u32 count = countIn;\n"),
]:
    args = sig.replace("const R1DMorphAtomicData *", "").replace("R1Atomic *", "").replace("u32 ", "").replace("In", "")
    REPL[name] = [(OLD, tail2(sig, pre, SD + "            R1DMorphAtomicCopyTail(%s);\n" % args, OD, False))]

BODY = OLD.replace("void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {", "static inline void *R1DMorphAtomicCopy(%s) {\n%s")
WRAP = "\nvoid *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    return R1DMorphAtomicCopy(dst, src);\n}"
REPL["G0"] = [(OLD, BODY % ("R1Atomic *dst, const R1Atomic *src", "") + WRAP)]
REPL["G1"] = [(OLD, BODY % ("R1Atomic *dst, const R1Atomic *src", "    dst = (R1Atomic *)dst;\n") + WRAP)]
REPL["G2"] = [(OLD, BODY % ("R1Atomic *dst, const R1Atomic *src", "    src = (const R1Atomic *)src;\n") + WRAP)]
REPL["G3"] = [(OLD, BODY % ("R1Atomic *dst, const R1Atomic *src", "    dst = (R1Atomic *)dst;\n    src = (const R1Atomic *)src;\n") + WRAP)]

ANCH = "    const R1DMorphAtomicData *srcData;\n"
def body2(sig, writes, decls=None):
    b = OLD.replace("void *fn_80444088(R1Atomic *dst, const R1Atomic *src) {", "static inline void *R1DMorphAtomicCopy(%s) {" % sig)
    if decls is not None:
        b = b.replace("    u32 count;\n    R1DMorphAtomicData *dstData;\n    const R1DMorphAtomicData *srcData;\n", decls)
        return b.replace(decls, decls + writes, 1) + WRAP
    return b.replace(ANCH, ANCH + writes, 1) + WRAP
S = "R1Atomic *dst, const R1Atomic *src"
REPL["G1"] = [(OLD, body2(S, "    dst = (R1Atomic *)dst;\n"))]
REPL["G2"] = [(OLD, body2(S, "    src = (const R1Atomic *)src;\n"))]
REPL["G3"] = [(OLD, body2(S, "    dst = (R1Atomic *)dst;\n    src = (const R1Atomic *)src;\n"))]
import itertools
DL = {"c": "    u32 count;\n", "d": "    R1DMorphAtomicData *dstData;\n", "s": "    const R1DMorphAtomicData *srcData;\n"}
for p in itertools.permutations("cds"):
    k = "".join(p)
    decls = "".join(DL[x] for x in p)
    REPL["H0" + k] = [(OLD, body2(S, "", decls))]
    REPL["H1" + k] = [(OLD, body2(S, "    dst = (R1Atomic *)dst;\n", decls))]

KB = """%s {
    u32 count;
    R1DMorphAtomicData *dstData;
%s    if (((const R1Atomic *)src)->m_geometry != NULL) {
        count = fn_80443A54(((const R1Atomic *)src)->m_geometry);
        if (count != 0) {
            src = (const u8 *)src + lbl_805F1430;
            dstData = (R1DMorphAtomicData *)((u8 *)D + lbl_805F1430);
            if (R1DMorphAtomicCreateValues(D, dstData) != NULL) {
                if (((const R1DMorphAtomicData *)src)->m_values != NULL) {
                    memcpy(dstData->m_values, ((const R1DMorphAtomicData *)src)->m_values, count * sizeof(float));
                } else {
                    memset(dstData->m_values, 0, count * sizeof(float));
                }
            }
            dstData->m_animation = NULL;
            dstData->m_renderCallBack = ((const R1DMorphAtomicData *)src)->m_renderCallBack;
        }
    }
    return D;
}"""
P = "void *fn_80444088(R1Atomic *dst, const void *src)"
REPL["K1"] = [(OLD, KB.replace("D", "dst").replace("dstData", "dstData") % (P, ""))]
def kb(sig, pre, D):
    return KB.replace("(u8 *)D", "(u8 *)" + D).replace("Values(D,", "Values(" + D + ",").replace("return D;", "return %s;" % D) % (sig, pre)
REPL["K1"] = [(OLD, kb(P, "", "dst"))]
IS = "static inline void *R1DMorphAtomicCopy(R1Atomic *dst, const void *src)"
REPL["K2"] = [(OLD, kb(IS, "", "dst") + "\nvoid *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    return R1DMorphAtomicCopy(dst, src);\n}")]
REPL["K3"] = [(OLD, kb(IS, "    R1Atomic *d = dst;\n", "d") + "\nvoid *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    return R1DMorphAtomicCopy(dst, src);\n}")]
REPL["K4"] = [(OLD, kb(IS.replace("R1Atomic *dst", "R1Atomic *dstIn"), "    R1Atomic *dst;\n", "dst").replace("    if (((", "    dst = dstIn;\n    if (((", 1) + "\nvoid *fn_80444088(R1Atomic *dst, const R1Atomic *src) {\n    return R1DMorphAtomicCopy(dst, src);\n}")]
REPL["K5"] = [(OLD, kb(P, "", "dst").replace("    u32 count;\n    R1DMorphAtomicData *dstData;\n", "    R1DMorphAtomicData *dstData;\n    u32 count;\n"))]

# one more (coalesced) neighbour for dst: named locals at the copy/clear arms
MC = "                    memcpy(dstData->m_values, srcData->m_values, count * sizeof(float));\n"
MS = "                    memset(dstData->m_values, 0, count * sizeof(float));\n"
ARMS = {
 "L1": (MC, "                    float *v = dstData->m_values;\n                    memcpy(v, srcData->m_values, count * sizeof(float));\n"),
 "L2": (MS, "                    float *v = dstData->m_values;\n                    memset(v, 0, count * sizeof(float));\n"),
 "L3": (MC, "                    const float *v = srcData->m_values;\n                    memcpy(dstData->m_values, v, count * sizeof(float));\n"),
 "L4": (MC, "                    u32 n = count * sizeof(float);\n                    memcpy(dstData->m_values, srcData->m_values, n);\n"),
 "L5": (MS, "                    u32 n = count * sizeof(float);\n                    memset(dstData->m_values, 0, n);\n"),
}
for k, (a, b) in ARMS.items():
    REPL[k] = [(a, b)]
REPL["L6"] = [ARMS["L1"], ARMS["L2"]]
REPL["L7"] = [ARMS["L4"], ARMS["L5"]]
REPL["L8"] = [("                if (srcData->m_values != NULL) {\n", "                const float *v = srcData->m_values;\n                if (v != NULL) {\n"), (MC, MC.replace("srcData->m_values,", "v,"))]

# a kept call-result copy in CreateValues (coalesced, but a neighbour of dst)
E1 = ("        error[1] = fn_8047DC28(0x80000013, bytes);\n", "        error[1] = (u32)fn_8047DC28(0x80000013, bytes);\n")
CV_OLD = """    u32 bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
"""
REPL["M1"] = [(CV_OLD, """    u32 bytes = fn_80443A54(atomic->m_geometry) * sizeof(float);
    float *values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
    data->m_values = values;
""")]
REPL["M2"] = [(CV_OLD, """    u32 n = fn_80443A54(atomic->m_geometry);
    u32 bytes = n * sizeof(float);
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
""")]
REPL["M3"] = [(CV_OLD, """    u32 bytes;
    bytes = fn_80443A54(atomic->m_geometry);
    bytes *= sizeof(float);
    data->m_values = (float *)((void *(*)(u32, u32))*(u32 *)(lbl_805F15B4 + 0x108))(bytes, 0x30122);
""")]
REPL["M4"] = [("            if (R1DMorphAtomicCreateValues(dst, dstData) != NULL) {\n", "            R1Atomic *made = R1DMorphAtomicCreateValues(dst, dstData);\n            if (made != NULL) {\n")]
REPL["M5"] = [("        count = fn_80443A54(src->m_geometry);\n", "        count = (u32)fn_80443A54(src->m_geometry);\n")]

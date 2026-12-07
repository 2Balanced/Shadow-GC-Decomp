"""Wave 56 (X1): fn_804175C8 combinations: clearing loop and s_done loop as expanded inlines (own
counters), s_done loop's index a caller local (ix), &s_done an inline local, the last loop's layer
through LayerAt, the first loop's offset a declared local; the weight's place in the inline."""
import itertools
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
e = SRC.index("\n}\n", a) + 3
FN = SRC[a:e]
ANCH = "/* Applies the layers of a play work to their matrices and moves the root. */"
def dedent(t, n):
    return "\n".join(l[n:] if l.startswith(" " * n) else l for l in t.split("\n"))
c0 = FN.index("        for (i = 0; i < work->m_layerCount; i++) {\n            index = work->m_order[i];\n            if (index == -1) {\n                break;\n            }\n            s_done[index] = 0;")
c1 = FN.index("\n        }\n", c0) + len("\n        }\n")
CLR = FN[c0:c1]
CLR_INL = "inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n\n" + dedent(CLR, 4) + "}\n"
s0 = FN.index("            for (i = 0; i < work->m_layerCount; i++) {\n                index = work->m_order[i];\n                if (index == -1) {\n                    break;\n                }\n                if (s_done[index] != 0) {")
s1 = FN.index("        } while (again);")
SD = FN[s0:s1]
SD_BODY = dedent(SD, 8).replace("layer = LayerAt(work, index);", "layer = &work->m_layers[index];")
FINAL_OLD = "            layer = &work->m_layers[idx];\n            if (!(layer->m_flags & 4)) {"
FINAL_NEW = "            layer = LayerAt(work, idx);\n            if (!(layer->m_flags & 4)) {"
FIRST = "    for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];\n        if (index == -1) {\n            break;\n        }\n        layer = &work->m_layers[index];\n        if (i != 0 && !(layer->m_flags & 4)) {"
FIRST_OFF = FIRST.replace("for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];",
    "for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n        index = *(int *)((u8 *)work->m_order + off);")
DECL_HEAD = "    int n;\n    int idx;\n    int j;\n    int index;\n"
HEAD_IX = "    int n;\n    int idx;\n    int ix;\n    int j;\n    int index;\n"
DECL_LAST = "    Vec3f rootMove;\n    Vec3f position;\n"
def fnrep(pairs):
    f = FN
    for o, n in pairs:
        assert o in f, o[:60]
        f = f.replace(o, n, 1)
    return f
def sd_inl(decls, body):
    return ("inline void BlendRootMoves(MotionPlayWork *work, int &index, Vec3f &root) {\n" + decls + body + "}\n")
LOC = ["    int i;\n", "    int parent;\n", "    MotionLayer *layer;\n", "    MotionWeightScale *scale;\n", "    float weight;\n", "    Vec3f *dst;\n", "    Vec3f *src;\n"]
DONE = "    s32 *done = s_done;\n"
def decls(done, wpos):
    l = [x for x in LOC if "weight" not in x]
    l.insert(wpos, "    float weight;\n")
    if done:
        l.insert(0, DONE)
    return "".join(l)
REPL = {"base": []}
for clr, off, done, wpos in itertools.product((0, 1), (0, 1), (0, 1), (0, 4, 7)):
    body = SD_BODY.replace("s_done[index]", "done[index]") if done else SD_BODY
    pairs = [(SD, "            BlendRootMoves(work, ix, root);\n"), (DECL_HEAD, HEAD_IX), (FINAL_OLD, FINAL_NEW)]
    pre = sd_inl(decls(done, wpos), body)
    if clr:
        pairs.append((CLR, "        ClearRootFlags(work);\n"))
        pre = CLR_INL + pre
    if off:
        pairs += [(FIRST, FIRST_OFF), (DECL_LAST, DECL_LAST + "    int off;\n")]
    REPL["c%d_o%d_d%d_w%d" % (clr, off, done, wpos)] = [(FN, fnrep(pairs)), (ANCH, pre + ANCH)]
REPL = {}
BEST = dict(clr=1, done=1, wpos=4)
def build(offdecl=None, offexpr="*(int *)((u8 *)work->m_order + off)", clr=1, clrown=None, extra=()):
    body = SD_BODY.replace("s_done[index]", "done[index]")
    pairs = [(SD, "            BlendRootMoves(work, ix, root);\n"), (DECL_HEAD, HEAD_IX), (FINAL_OLD, FINAL_NEW)]
    pre = sd_inl(decls(1, 4), body)
    if clr:
        pairs.append((CLR, "        ClearRootFlags(work);\n"))
        pre = CLR_INL + pre
    if offdecl:
        anchor, line = offdecl
        fo = FIRST.replace("for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];",
            "for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n        index = " + offexpr + ";")
        pairs += [(FIRST, fo), (anchor, anchor + line) if anchor != "TOP" else ("    int n;\n", line + "    int n;\n")]
    pairs += list(extra)
    return [(FN, fnrep(pairs)), (ANCH, pre + ANCH)]
SLOTS = {"last": "    Vec3f position;\n", "afterhdr": "    MotionBody *header;\n", "afterscale": "    MotionWeightScale *scale;\n",
         "afterweight": "    float weight;\n", "afterdst": "    Vec3f *dst;\n", "aftersrc": "    Vec3f *src;\n", "aftertop": "    Mtx34f *top;\n"}
for sk, anc in SLOTS.items():
    for ty in ("int", "u32", "s32"):
        REPL["off_%s_%s" % (sk, ty)] = build((anc, "    %s off;\n" % ty))
REPL["off_last_idx"] = build((SLOTS["last"], "    int off;\n"), "*(int *)((char *)work->m_order + off)")
REPL = {}
CLR_OFF = CLR.replace("for (i = 0; i < work->m_layerCount; i++) {\n            index = work->m_order[i];",
    "for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n            index = *(int *)((u8 *)work->m_order + off);")
L = (SLOTS["last"], "    int off;\n")
REPL["A_clroff_inplace"] = build(L, clr=0, extra=[(CLR, CLR_OFF)])
CLR_INL_OFF = "inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n    int off;\n\n" + dedent(CLR_OFF, 4) + "}\n"
CLR_INL_OFF2 = "inline void ClearRootFlags(MotionPlayWork *work) {\n    int off;\n    int i;\n    int index;\n\n" + dedent(CLR_OFF, 4) + "}\n"
for nm, ci in (("B_clrinl_off", CLR_INL_OFF), ("B_clrinl_off2", CLR_INL_OFF2)):
    r = build(L, clr=1)
    r[1] = (ANCH, r[1][1].replace(CLR_INL, ci))
    REPL[nm] = r
HEAD_C = "    int n;\n    int idx;\n    int ix;\n    int c;\n    int j;\n    int index;\n"
CLR_C = CLR.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (c = 0; c < work->m_layerCount; c++) {").replace("work->m_order[i]", "work->m_order[c]")
REPL["C_clr_own_c"] = build(L, clr=0, extra=[(CLR, CLR_C), (HEAD_IX, HEAD_C)])
REPL["C_clr_own_c_noinl_noff"] = build(None, clr=0, extra=[(CLR, CLR_C), (HEAD_IX, HEAD_C)])
REPL = {}
def withclr(ci, call="        ClearRootFlags(work);\n", off=True):
    r = build(L if off else None, clr=1)
    fn = r[0][1].replace("        ClearRootFlags(work);\n", call)
    return [(FN, fn), (ANCH, r[1][1].replace(CLR_INL, ci))]
CB = dedent(CLR, 4)
REPL["k_param0"] = withclr("inline void ClearRootFlags(MotionPlayWork *work, int i) {\n    int index;\n\n" + CB.replace("for (i = 0; ", "for (; ") + "}\n", "        ClearRootFlags(work, 0);\n")
REPL["k_idxfirst"] = withclr("inline void ClearRootFlags(MotionPlayWork *work) {\n    int index;\n    int i;\n\n" + CB + "}\n")
REPL["k_while"] = withclr("inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n\n    i = 0;\n" + CB.replace("for (i = 0; i < work->m_layerCount; i++) {", "while (i < work->m_layerCount) {").replace("        s_rootSet[index] = 0;\n", "        s_rootSet[index] = 0;\n        i++;\n") + "}\n")
REPL["k_zero"] = withclr("inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n\n" + CB.replace("= 0;\n        s_rootSet[index] = 0;", "= i - i;\n        s_rootSet[index] = 0;") + "}\n")
REPL["k_list"] = withclr("inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n    s32 *order;\n\n" + CB.replace("index = work->m_order[i];", "order = work->m_order;\n        index = order[i];") + "}\n")
REPL["k_ofs_param"] = withclr("inline void ClearRootFlags(MotionPlayWork *work, int i) {\n    int index;\n\n" + CB.replace("for (i = 0; ", "for (; ") + "}\n", "        i = 0;\n        ClearRootFlags(work, i);\n")
REPL["noff_k_param0"] = withclr("inline void ClearRootFlags(MotionPlayWork *work, int i) {\n    int index;\n\n" + CB.replace("for (i = 0; ", "for (; ") + "}\n", "        ClearRootFlags(work, 0);\n", off=False)
REPL = {}
def build2(done=1, wref=1, dpos="first", sig_extra="", call_extra="", donedecl=DONE, final=True, off=False):
    body = SD_BODY.replace("s_done[index]", "done[index]") if done else SD_BODY
    l = [x for x in LOC if not (wref and "weight" in x)]
    if done == 1:
        if dpos == "first": l.insert(0, donedecl)
        elif dpos == "afteri": l.insert(1, donedecl)
        else: l.append(donedecl)
    sig = "MotionPlayWork *work, int &index, " + ("float &weight, " if wref else "") + "Vec3f &root" + sig_extra
    call = "            BlendRootMoves(work, ix, " + ("weight, " if wref else "") + "root" + call_extra + ");\n"
    pairs = [(SD, call), (DECL_HEAD, HEAD_IX), (CLR, "        ClearRootFlags(work);\n")]
    if final: pairs.append((FINAL_OLD, FINAL_NEW))
    if off: pairs += [(FIRST, FIRST_OFF), L]
    pre = CLR_INL + "inline void BlendRootMoves(" + sig + ") {\n" + "".join(l) + body + "}\n"
    return [(FN, fnrep(pairs)), (ANCH, pre + ANCH)]
REPL["w_d1"] = build2()
REPL["w_d0"] = build2(done=0)
REPL["w_d1_afteri"] = build2(dpos="afteri")
REPL["w_d1_last"] = build2(dpos="last")
REPL["w_dparam"] = build2(done=2, sig_extra=", s32 *done", call_extra=", s_done")
REPL["w_dparam_mid"] = [(a, b.replace("int &index, float &weight, Vec3f &root, s32 *done", "s32 *done, int &index, float &weight, Vec3f &root").replace("ix, weight, root, s_done", "s_done, ix, weight, root")) for a, b in build2(done=2, sig_extra=", s32 *done", call_extra=", s_done")]
REPL["w_d1_nofinal"] = build2(final=False)
REPL["w_d0_nofinal"] = build2(done=0, final=False)
REPL = {}
ORDERAT = "inline int OrderAt(MotionPlayWork *work, int i) {\n    return work->m_order[i];\n}\n"
def addf(r, pairs, pre=""):
    fn = r[0][1]
    for o, n in pairs:
        assert o in fn, o
        fn = fn.replace(o, n, 1)
    return [(FN, fn), (ANCH, pre + r[1][1])]
IDXO = "            idx = work->m_order[n];\n"
REPL["F1"] = addf(build2(), [(IDXO, "            idx = OrderAt(work, n);\n")], ORDERAT)
REPL["F2"] = addf(build2(final=False), [(IDXO, "            idx = OrderAt(work, n);\n")], ORDERAT)
REPL["F1_d0"] = addf(build2(done=0), [(IDXO, "            idx = OrderAt(work, n);\n")], ORDERAT)
REPL["w_d1_off"] = build2(off=True)
REPL = {}
def F(**kw):
    off = kw.pop("off", None)
    r = addf(build2(**kw), [(IDXO, "            idx = OrderAt(work, n);\n")], ORDERAT)
    if off:
        anchor, line = off
        r = addf(r, [(FIRST, FIRST_OFF), (anchor, anchor + line)])
    return r
REPL["F1"] = F()
for sk in ("last", "afterhdr", "aftersrc"):
    REPL["F1_off_" + sk] = F(off=(SLOTS[sk], "    int off;\n"))
REPL = {}
r = F()
REPL["T2_clrinl_off"] = [r[0], (ANCH, r[1][1].replace(CLR_INL, CLR_INL_OFF))]
REPL["T2b_clrinl_off2"] = [r[0], (ANCH, r[1][1].replace(CLR_INL, CLR_INL_OFF2))]
REPL = {}
r = F()
FI_IDX = "    for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];\n        if (index == -1) {\n            break;\n        }\n        layer = &work->m_layers[index];\n        if (i != 0"
def F1x(pairs, pre=""):
    return addf(F(), pairs, pre)
REPL["S1_orderat"] = F1x([(FI_IDX, FI_IDX.replace("index = work->m_order[i];", "index = OrderAt(work, i);"))])
REPL["S3_assigncond"] = F1x([(FI_IDX, FI_IDX.replace("index = work->m_order[i];\n        if (index == -1) {", "if ((index = work->m_order[i]) == -1) {"))])
REPL["S1b_orderat_layerat"] = F1x([(FI_IDX, FI_IDX.replace("index = work->m_order[i];", "index = OrderAt(work, i);").replace("layer = &work->m_layers[index];", "layer = LayerAt(work, index);"))])
REPL["S6_layerat"] = F1x([(FI_IDX, FI_IDX.replace("layer = &work->m_layers[index];", "layer = LayerAt(work, index);"))])
for slot in ("TOP", "    int index;\n", "    MotionLayer *layer;\n", "    int i;\n", "    Mtx34f *top;\n"):
    pairs = [(FI_IDX, FI_IDX.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (k = 0; k < work->m_layerCount; k++) {").replace("m_order[i]", "m_order[k]").replace("if (i != 0", "if (k != 0"))]
    pairs.append(("    int n;\n", "    int k;\n    int n;\n") if slot == "TOP" else (slot, slot + "    int k;\n"))
    REPL["S5_k_" + slot.strip().split()[-1].strip(";*") if slot != "TOP" else "S5_k_top"] = F1x(pairs)
REPL = {}
OFFL = (SLOTS["last"], "    int off;\n")
def Fo(clr_inl=None, pairs=(), pre=""):
    r = F(off=OFFL)
    if clr_inl is not None:
        r = [r[0], (ANCH, r[1][1].replace(CLR_INL, clr_inl))]
    return addf(r, list(pairs), pre)
CB = dedent(CLR, 4)
REPL["o_base"] = Fo()
REPL["o_clr_noinl"] = addf(Fo(""), [("        ClearRootFlags(work);\n", CLR)])
REPL["o_clr_noinl_j"] = addf(Fo(""), [("        ClearRootFlags(work);\n", CLR.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (j = 0; j < work->m_layerCount; j++) {").replace("m_order[i]", "m_order[j]"))])
REPL["o_clr_noinl_n"] = addf(Fo(""), [("        ClearRootFlags(work);\n", CLR.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (n = 0; n < work->m_layerCount; n++) {").replace("m_order[i]", "m_order[n]"))])
REPL["o_clr_inl_i_param"] = Fo("inline void ClearRootFlags(MotionPlayWork *work, int &i) {\n    int index;\n\n" + CB + "}\n", [("        ClearRootFlags(work);\n", "        ClearRootFlags(work, i);\n")])
REPL["o_clr_inl_count"] = Fo("inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n    int count;\n\n" + CB.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (i = 0; i < (count = work->m_layerCount); i++) {") + "}\n")
REPL["o_clr_inl_u"] = Fo("inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    s32 index;\n\n" + CB.replace("s_done[index] = 0;\n    s_rootSet[index] = 0;", "s_done[index] = s_rootSet[index] = 0;") + "}\n")
for p in ("opt_propagation off", "opt_lifetimes off", "opt_loop_invariants off", "opt_strength_reduction_strict on", "opt_dead_assignments off", "opt_common_subs off"):
    pr = p.split()[0]
    r = Fo()
    REPL["o_pr_" + pr] = [(FN, "#pragma " + p + "\n" + r[0][1] + "#pragma " + pr + " reset\n"), r[1]]
REPL = {}
def clr_with(cnt, idxv):
    t = CLR.replace("for (i = 0; i < work->m_layerCount; i++) {", "for (%s = 0; %s < work->m_layerCount; %s++) {" % (cnt, cnt, cnt)).replace("m_order[i]", "m_order[%s]" % cnt)
    return t.replace("index = work", "%s = work" % idxv).replace("if (index == -1)", "if (%s == -1)" % idxv).replace("s_done[index]", "s_done[%s]" % idxv).replace("s_rootSet[index]", "s_rootSet[%s]" % idxv)
for cnt in ("j", "n", "idx", "ix", "parent", "moved"):
    for idxv in ("index", "idx", "ix", "parent", "j"):
        if cnt == idxv: continue
        REPL["c_%s_%s" % (cnt, idxv)] = addf(Fo(""), [("        ClearRootFlags(work);\n", clr_with(cnt, idxv))])
REPL = {}
FI0 = "    for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];\n"
def G(new, decl=None, pre=""):
    r = F()
    pairs = [(FI0, new)]
    if decl:
        pairs.append((SLOTS["last"], SLOTS["last"] + decl))
    return addf(r, pairs, pre)
REPL["g_offmul"] = G("    for (i = 0; i < work->m_layerCount; i++) {\n        off = i * 4;\n        index = *(int *)((u8 *)work->m_order + off);\n", "    int off;\n")
REPL["g_kcopy"] = G("    for (i = 0; i < work->m_layerCount; i++) {\n        k = i;\n        index = work->m_order[k];\n", "    int k;\n")
REPL["g_order_local"] = G("    for (i = 0; i < work->m_layerCount; i++) {\n        order = work->m_order;\n        index = order[i];\n", "    s32 *order;\n")
REPL["g_ptradd"] = G("    for (i = 0; i < work->m_layerCount; i++) {\n        index = *(work->m_order + i);\n")
REPL["g_offmul_shift"] = G("    for (i = 0; i < work->m_layerCount; i++) {\n        off = i << 2;\n        index = *(int *)((u8 *)work->m_order + off);\n", "    int off;\n")
REPL["g_offdecl_unused"] = G(FI0, "    int off;\n")
REPL["g_off_while"] = G("    i = 0;\n    off = 0;\n    for (; i < work->m_layerCount; i++, off += 4) {\n        index = *(int *)((u8 *)work->m_order + off);\n", "    int off;\n")
REPL["g_off_u8"] = G("    for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n        index = *(s32 *)((char *)work->m_order + off);\n", "    u32 off;\n")
REPL["g_off_ptr"] = G("    for (i = 0, off = 0; i < work->m_layerCount; i++, off++) {\n        index = work->m_order[off];\n", "    int off;\n")
REPL = {}
FINAL_HEAD = "        for (n = 0; n < work->m_layerCount; n++) {\n            idx = OrderAt(work, n);\n"
AGAIN_HEAD = "            for (i = 0, again = 0; i < work->m_layerCount; i++) {\n                index = work->m_order[i];\n"
REPL["e1_final_off"] = addf(Fo(), [(FINAL_HEAD, "        for (n = 0, off2 = 0; n < work->m_layerCount; n++, off2 += 4) {\n            idx = *(int *)((u8 *)work->m_order + off2);\n"), (SLOTS["last"] + "    int off;\n", SLOTS["last"] + "    int off;\n    int off2;\n")])
REPL["e2_again_off"] = addf(Fo(), [(AGAIN_HEAD, "            for (i = 0, again = 0, off2 = 0; i < work->m_layerCount; i++, off2 += 4) {\n                index = *(int *)((u8 *)work->m_order + off2);\n"), (SLOTS["last"] + "    int off;\n", SLOTS["last"] + "    int off;\n    int off2;\n")])
REPL["e4_first_both"] = addf(Fo(), [("        index = *(int *)((u8 *)work->m_order + off);\n        if (index == -1) {\n            break;\n        }\n        layer = &work->m_layers[index];\n        if (i != 0",
    "        index = *(int *)((u8 *)work->m_order + off);\n        if (work->m_order[i] == -1) {\n            break;\n        }\n        layer = &work->m_layers[index];\n        if (i != 0")])
REPL = {}
# Kept (wave 56): F1 = clearing loop and s_done loop as expanded inlines, &s_done an inline local,
# the weight by reference, the last loop's index through OrderAt and its layer through LayerAt.
REPL["F1"] = F()

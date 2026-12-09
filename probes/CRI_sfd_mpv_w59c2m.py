# wave 59 C2: fn_803F5F78 structure: retail's d test, nw outside TcOut, kept pointers.
SCORE = ["fn_803F5F78"]
GE = [("        if (d < 0 || pic->x30 == 0", "        if (d >= 0 || pic->x30 == 0")]
NW = [("static inline s32 SfdMpvTcOut(SfdMpvHn *hn, s32 nw) {", "static inline s32 SfdMpvTcOut(SfdMpvHn *hn) {"),
      ("    if (nw == 0) {\n        return 0;\n    }\n    if (tc->valid == 0) {", "    if (tc->valid == 0) {"),
      ("SfdMpvTcOut(hn, nw) != 0) {", "(nw != 0 && SfdMpvTcOut(hn) != 0)) {")]
SQ = [("    SfdMpvFrmInfo *info;\n    w->bufs.pair[0].len = 0;", "    SfdMpvFrmInfo *info;\n    SfdMpvSeq *sq;\n    w->bufs.pair[0].len = 0;"),
      ("    w2 = hn->work;\n    if (hn->seq.x10 != 0) {", "    sq = &hn->seq;\n    w2 = hn->work;\n    if (sq->x10 != 0) {"),
      ("    hn->seq.x00 = pic->x00;\n    hn->seq.x04 = pic->x04;\n    hn->seq.x08 = pic->x08;\n    hn->seq.x0c = pic->x0C;\n    hn->seq.x14 = pic->x10;\n    hn->seq.x10 = st;\n    hn->seq.x20 = u;\n    return fn_803F5134(hn, &hn->seq);",
       "    sq->x00 = pic->x00;\n    sq->x04 = pic->x04;\n    sq->x08 = pic->x08;\n    sq->x0c = pic->x0C;\n    sq->x14 = pic->x10;\n    sq->x10 = st;\n    sq->x20 = u;\n    return fn_803F5134(hn, sq);")]
AB = [("    s32 a;\n    s32 b;\n    s32 st;", "    s32 a;\n    s32 b;\n    s32 a2;\n    s32 b2;\n    s32 st;"),
      ("        fn_803FCE40(&v2, &a, &b);\n        tc->v = v2;\n        tc->x24 = a;\n        tc->x28 = b;", "        fn_803FCE40(&v2, &a2, &b2);\n        tc->v = v2;\n        tc->x24 = a2;\n        tc->x28 = b2;")]
REPL = {"base": [], "ge": GE, "nw": NW, "genw": GE + NW, "genwsq": GE + NW + SQ, "genwsqab": GE + NW + SQ + AB, "sq": SQ, "ab": AB}
G = GE + NW + SQ + AB
A0 = "s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {"
B0 = "void fn_803F5AA8(SfdMpvHn *hn, SfdMpvPic *pic, s32 reset) {"
PROP = [(A0, "#pragma opt_propagation off\n" + A0), (B0, "#pragma opt_propagation reset\n" + B0)]
MX = [("    SfdMpvTc *tc;\n    SfdMpvTcv v2;", "    SfdMpvTc *tc;\n    SfdMpvTc *mx;\n    SfdMpvTcv v2;"),
      ("    v3 = hn->tm.tcv;\n    fn_803FCE40(&v3, &a, &b);\n    tc = &hn->tm.tcC0;", "    tc = &hn->tm.tcC0;\n    mx = &hn->tm.tc68;\n    v3 = hn->tm.tcv;\n    fn_803FCE40(&v3, &a, &b);"),
      ("    if (hn->tm.tc68.x24 <= tc->x24) {\n        hn->tm.tc68 = *tc;", "    if (mx->x24 <= tc->x24) {\n        *mx = *tc;")]
TCO = [("    SfdMpvTcv v;\n    s32 a;\n    s32 b;\n    s32 c;\n    s32 k;", "    SfdMpvTcv v;\n    s32 a;\n    s32 c;\n    s32 b;\n    s32 k;")]
ORD = [("    s32 a;\n    s32 b;\n    s32 a2;\n    s32 b2;\n    s32 st;\n    s32 u;\n    s32 uv;\n    s32 x;", "    s32 b2;\n    s32 a2;\n    s32 b;\n    s32 a;\n    s32 x;\n    s32 uv;\n    s32 u;\n    s32 st;")]
REPL = {"g": G, "gprop": G + PROP, "gmx": G + MX, "gmxprop": G + MX + PROP, "gtco": G + TCO, "gord": G + ORD, "gall": G + MX + TCO + ORD}
GA = G + MX + TCO + ORD
W1 = [("    SfdMpvTc *tc = &hn->tm.tc68;\n    SfdMpvTcv v;\n    s32 a;\n    s32 c;", "    SfdMpvTc *tc;\n    SfdMpvTcv v;\n    s32 a;\n    s32 c;"),
      ("    if (tc->valid == 0) {\n        return 0;\n    }\n    v = hn->tm.tcv;", "    { SfdMpvTc *p = &hn->tm.tc68; tc = p++; }\n    if (tc->valid == 0) {\n        return 0;\n    }\n    v = hn->tm.tcv;")]
W2 = [("    tc = &hn->tm.tc3c;\n    if (tc->valid == 0) {", "    { SfdMpvTc *p = &hn->tm.tc3c; tc = p++; }\n    if (tc->valid == 0) {")]
W3 = [("    tc = &hn->tm.tcC0;\n    mx = &hn->tm.tc68;\n", "    { SfdMpvTc *p = &hn->tm.tcC0; SfdMpvTc *q = &hn->tm.tc68; tc = p++; mx = q++; }\n")]
W3b = [("    tc = &hn->tm.tcC0;\n    mx = &hn->tm.tc68;\n", "    { SfdMpvTc *q = &hn->tm.tc68; SfdMpvTc *p = &hn->tm.tcC0; mx = q++; tc = p++; }\n")]
REPL = {"ga": GA, "w1": GA + W1, "w2": GA + W2, "w3": GA + W3, "w123": GA + W1 + W2 + W3, "w123b": GA + W1 + W2 + W3b}
GB = GA + W1 + W2 + W3b
K = [("    k = fn_803FC0D8(hn, 0x35);\n    if (a <= c) {\n        return 1;\n    }\n    if (a >= c + b * k) {", "    k = b * fn_803FC0D8(hn, 0x35);\n    if (a <= c) {\n        return 1;\n    }\n    if (a >= c + k) {")]
DT = [("    s64 e;\n    SfdMpvPtsRec pk;", "    s64 e;\n    s64 t;\n    SfdMpvPtsRec pk;"),
      ("            d = pk.t - hn->tm.x150;\n            d = (d > 0) ? d : 0;", "            t = pk.t - hn->tm.x150;\n            t = (t > 0) ? t : 0;"),
      ("                d += (s64)(w2->x11C + k) * 90000000 / rt;\n                d = (d > 0) ? d : 0;\n            }\n        }\n    }",
       "                t += (s64)(w2->x11C + k) * 90000000 / rt;\n                t = (t > 0) ? t : 0;\n            }\n            d = t;\n        }\n    }")]
DTe = [("            d = pk.t - hn->tm.x150;\n            d = (d > 0) ? d : 0;", "            e = pk.t - hn->tm.x150;\n            e = (e > 0) ? e : 0;"),
      ("                d += (s64)(w2->x11C + k) * 90000000 / rt;\n                d = (d > 0) ? d : 0;\n            }\n        }\n    }",
       "                e += (s64)(w2->x11C + k) * 90000000 / rt;\n                e = (e > 0) ? e : 0;\n            }\n            d = e;\n        }\n    }")]
REPL = {"gb": GB, "k": GB + K, "dt": GB + DT, "dte": GB + DTe, "kdt": GB + K + DT, "kdte": GB + K + DTe}
GC = GB + K
BLOCK_OLD = """    p = fn_803D7038(ck->data, ck->len, 4);
    nw = w->x110;
    w2 = hn->work;
    d = -1;
    pts = -1;
    if (p != NULL) {
        fn_803FB4C0(hn, hn->x1FC8, p, &pk);
        if (pk.t >= 0) {
            rt = lbl_80518908[pic->x10];
            tref = pic->x14;
            if (hn->tm.x150 < 0) {
                e = pk.t - (s64)tref * 90000000 / rt;
                hn->tm.x150 = (e > 0) ? e : 0;
            }
            d = pk.t - hn->tm.x150;
            d = (d > 0) ? d : 0;
            if (fn_803A8DA8(&w2->pts, &pk, 4) != 0) {
                w2->pts = pk;
                w2->x11C = 0;
                w2->x118 = tref;
                if (pic->x18 == 3) {
                    w2->x120 = 1;
                } else {
                    w2->x120 = 0;
                }
                pts = pk.t;
            } else {
                if (nw != 0) {
                    w2->x11C = w2->x120 + w2->x11C + 1;
                    w2->x120 = 0;
                    w2->x118 = 0;
                }
                k = tref - w2->x118;
                w2->x120 = (w2->x120 > k) ? w2->x120 : k;
                d += (s64)(w2->x11C + k) * 90000000 / rt;
                d = (d > 0) ? d : 0;
            }
        }
    }
    w->x1098 = pts;
"""
def inl(sig_extra, call, decl, body_pre="", ret="    *out = pts;\n    return d;\n"):
    body = BLOCK_OLD.split("    if (p != NULL) {", 1)[1]
    body = "    if (p != NULL) {" + body.rsplit("    w->x1098 = pts;\n", 1)[0]
    body = body.replace("hn->x1FC8", "id")
    fn = ("static inline s64 SfdMpvPicPts(SfdMpvHn *hn, s32 id, u8 *p, SfdMpvPic *pic, s32 nw, s64 *out) {\n" + decl
          + body_pre + body + ret + "}\n\n")
    return [("s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {\n", fn + "s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {\n"),
            (BLOCK_OLD, "    p = fn_803D7038(ck->data, ck->len, 4);\n    nw = w->x110;\n" + call)]
D1 = "    SfdMpvWork *w2 = hn->work;\n    s64 d = -1;\n    s64 pts = -1;\n    s64 e;\n    SfdMpvPtsRec pk;\n    s32 rt;\n    s32 tref;\n    s32 k;\n"
D2 = "    SfdMpvWork *w2;\n    s64 pts;\n    s64 d;\n    s64 e;\n    SfdMpvPtsRec pk;\n    s32 rt;\n    s32 tref;\n    s32 k;\n"
P2 = "    w2 = hn->work;\n    d = -1;\n    pts = -1;\n"
REPL = {"gc": GC,
        "inl1": GC + inl("", "    d = SfdMpvPicPts(hn, hn->x1FC8, p, pic, nw, &w->x1098);\n", D1),
        "inl2": GC + inl("", "    d = SfdMpvPicPts(hn, hn->x1FC8, p, pic, nw, &w->x1098);\n", D2, P2)}
INFO_OLD = """    info = SfdMpvGetFrmInfo(hn, hn->work);
    if (info != NULL && info->valid == 0) {
        info->len = (ck->len < 0x200) ? ck->len : 0x200;
        fn_803D35D4(info->data, ck->data, info->len);
        if (st == 0x3FFFF) {
            info->x04 = 0;
            info->x08 = 0;
        } else {
            info->x04 = st * 50;
            info->x08 = 1;
        }
        info->tc = hn->tm.tc3c;
        info->valid = 1;
    }
"""
INF_FN = """static inline void SfdMpvSetInfo(SfdMpvHn *hn, SfdChunk *ck, s32 st) {
    SfdMpvFrmInfo *info = SfdMpvGetFrmInfo(hn, hn->work);
    if (info != NULL && info->valid == 0) {
        info->len = (ck->len < 0x200) ? ck->len : 0x200;
        fn_803D35D4(info->data, ck->data, info->len);
        if (st == 0x3FFFF) {
            info->x04 = 0;
            info->x08 = 0;
        } else {
            info->x04 = st * 50;
            info->x08 = 1;
        }
        info->tc = hn->tm.tc3c;
        info->valid = 1;
    }
}

"""
SIG = "s32 fn_803F5F78(SfdMpvHn *hn, SfdChunk *ck, SfdSj *sj, s32 code, s32 *res) {\n"
INF1 = [(SIG, INF_FN + SIG), (INFO_OLD, "    SfdMpvSetInfo(hn, ck, st);\n"), ("    SfdMpvFrmInfo *info;\n    SfdMpvSeq *sq;", "    SfdMpvSeq *sq;")]
SUB = [("    u8 data[0x200];     /* 0x38 */\n    s32 len;            /* 0x238 */\n", "    struct {\n        u8 data[0x200];\n        s32 len;\n    } x38;              /* 0x38 */\n"),
       ("    u8 *p = info->data;", "    u8 *p = info->x38.data;"), ("    rec->len = info->len;", "    rec->len = info->x38.len;")]
INF_FN2 = INF_FN.replace("        info->len = (ck->len < 0x200) ? ck->len : 0x200;\n        fn_803D35D4(info->data, ck->data, info->len);",
    "        __typeof__(info->x38) *h = &info->x38;\n        h->len = (ck->len < 0x200) ? ck->len : 0x200;\n        fn_803D35D4(h->data, ck->data, h->len);")
INF2 = SUB + [(SIG, INF_FN2 + SIG), (INFO_OLD, "    SfdMpvSetInfo(hn, ck, st);\n"), ("    SfdMpvFrmInfo *info;\n    SfdMpvSeq *sq;", "    SfdMpvSeq *sq;")]
INF_FN3 = INF_FN.replace("        info->len = (ck->len < 0x200) ? ck->len : 0x200;\n        fn_803D35D4(info->data, ck->data, info->len);",
    "        info->x38.len = (ck->len < 0x200) ? ck->len : 0x200;\n        fn_803D35D4(info->x38.data, ck->data, info->x38.len);")
INF3 = SUB + [(SIG, INF_FN3 + SIG), (INFO_OLD, "    SfdMpvSetInfo(hn, ck, st);\n"), ("    SfdMpvFrmInfo *info;\n    SfdMpvSeq *sq;", "    SfdMpvSeq *sq;")]
REPL = {"gc": GC, "inf1": GC + INF1, "inf2": GC + INF2, "inf3": GC + INF3}
GD = GC + INF2
SEQ_OLD = "    sq->x00 = pic->x00;\n    sq->x04 = pic->x04;\n    sq->x08 = pic->x08;\n    sq->x0c = pic->x0C;\n    sq->x14 = pic->x10;\n    sq->x10 = st;\n    sq->x20 = u;\n    return fn_803F5134(hn, sq);"
SEQ_FN = "static inline s32 SfdMpvSetSeq(SfdMpvHn *hn, SfdMpvSeq *sq, SfdMpvPic *pic, s32 st, s32 u) {\n" + SEQ_OLD + "\n}\n\n"
SEQ1 = [(SIG, SEQ_FN + SIG), (SEQ_OLD, "    return SfdMpvSetSeq(hn, sq, pic, st, u);")]
SEQ_FN2 = "static inline s32 SfdMpvSetSeq(SfdMpvHn *hn, SfdMpvSeq *sq, SfdMpvPic *pic, s32 u, s32 st) {\n" + SEQ_OLD + "\n}\n\n"
SEQ2 = [(SIG, SEQ_FN2 + SIG), (SEQ_OLD, "    return SfdMpvSetSeq(hn, sq, pic, u, st);")]
XO = "                    w2->x11C = w2->x120 + w2->x11C + 1;"
X1 = [(XO, "                    w2->x11C = w2->x11C + w2->x120 + 1;")]
X2 = [(XO, "                    w2->x11C += w2->x120 + 1;")]
X4 = [(XO, "                    w2->x11C = 1 + w2->x120 + w2->x11C;")]
X5 = [(XO, "                    w2->x11C += 1 + w2->x120;")]
LO = "        h->len = (ck->len < 0x200) ? ck->len : 0x200;"
L1 = [(LO, "        h->len = (ck->len >= 0x200) ? 0x200 : ck->len;")]
L2 = [(LO, "        h->len = (ck->len > 0x200) ? 0x200 : ck->len;")]
L3 = [(LO, "        h->len = (0x200 > ck->len) ? ck->len : 0x200;")]
L4 = [(LO, "        h->len = (0x200 < ck->len) ? 0x200 : ck->len;")]
REPL = {"gd": GD, "seq1": GD + SEQ1, "seq2": GD + SEQ2, "x1": GD + X1, "x2": GD + X2, "x4": GD + X4, "x5": GD + X5,
        "l1": GD + L1, "l2": GD + L2, "l3": GD + L3, "l4": GD + L4}
GE2 = GD + X2 + L3
S1 = [(SEQ_OLD, "    sq->x10 = st;\n    sq->x20 = u;\n    sq->x00 = pic->x00;\n    sq->x04 = pic->x04;\n    sq->x08 = pic->x08;\n    sq->x0c = pic->x0C;\n    sq->x14 = pic->x10;\n    return fn_803F5134(hn, sq);")]
S2 = [(SEQ_OLD, "    sq->x20 = u;\n    sq->x10 = st;\n    sq->x00 = pic->x00;\n    sq->x04 = pic->x04;\n    sq->x08 = pic->x08;\n    sq->x0c = pic->x0C;\n    sq->x14 = pic->x10;\n    return fn_803F5134(hn, sq);")]
S3 = [(SEQ_OLD, "    sq->x10 = st;\n    sq->x00 = pic->x00;\n    sq->x04 = pic->x04;\n    sq->x08 = pic->x08;\n    sq->x0c = pic->x0C;\n    sq->x14 = pic->x10;\n    sq->x20 = u;\n    return fn_803F5134(hn, sq);")]
REPL = {"ge2": GE2, "s1": GE2 + S1, "s2": GE2 + S2, "s3": GE2 + S3}
PROP2 = [(SIG, "#pragma opt_propagation off\n" + SIG), (B0, "#pragma opt_propagation reset\n" + B0)]
REPL = {"ge2": GE2, "ge2p": GE2 + PROP2, "seq1p": GE2 + SEQ1 + PROP2, "seq2p": GE2 + SEQ2 + PROP2}
SEQ1 = [(SEQ_OLD, "    return SfdMpvSetSeq(hn, sq, pic, st, u);"), (SIG, SEQ_FN + SIG)]
SEQ2 = [(SEQ_OLD, "    return SfdMpvSetSeq(hn, sq, pic, u, st);"), (SIG, SEQ_FN2 + SIG)]
REPL = {"ge2": GE2, "seq1": GE2 + SEQ1, "seq2": GE2 + SEQ2, "seq1p": GE2 + SEQ1 + PROP2, "seq2p": GE2 + SEQ2 + PROP2}
GF = GE2 + SEQ1
REPL = {"gf": GF, "gfdt": GF + DT, "gfdte": GF + DTe}
GG = GF + DT
ID0 = ("    s64 t;\n    SfdMpvPtsRec pk;", "    s64 t;\n    s32 id;\n    SfdMpvPtsRec pk;")
IDc = ("        fn_803FB4C0(hn, hn->x1FC8, p, &pk);", "        fn_803FB4C0(hn, id, p, &pk);")
IDa = [ID0, IDc, ("    w2 = hn->work;\n    d = -1;\n    pts = -1;\n", "    w2 = hn->work;\n    id = hn->x1FC8;\n    d = -1;\n    pts = -1;\n")]
IDb = [ID0, IDc, ("    w2 = hn->work;\n    d = -1;\n    pts = -1;\n", "    w2 = hn->work;\n    d = -1;\n    pts = -1;\n    id = hn->x1FC8;\n")]
IDd = [ID0, IDc, ("    w2 = hn->work;\n    d = -1;\n    pts = -1;\n", "    id = hn->x1FC8;\n    w2 = hn->work;\n    d = -1;\n    pts = -1;\n")]
IDe = [("    s64 pts;\n", "    s32 id;\n    s64 pts;\n"), IDc, ("    w2 = hn->work;\n    d = -1;\n    pts = -1;\n", "    w2 = hn->work;\n    d = -1;\n    id = hn->x1FC8;\n    pts = -1;\n")]
REPL = {"gg": GG, "ida": GG + IDa, "idb": GG + IDb, "idd": GG + IDd, "ide": GG + IDe}
GH = GG + IDa
W3S = "    { SfdMpvTc *q = &hn->tm.tc68; SfdMpvTc *p = &hn->tm.tcC0; mx = q++; tc = p++; }\n"
O1 = [(W3S, "    { SfdMpvTc *p = &hn->tm.tcC0; SfdMpvTc *q = &hn->tm.tc68; mx = q++; tc = p++; }\n")]
O2 = [(W3S, "    { SfdMpvTc *q = &hn->tm.tc68; SfdMpvTc *p = &hn->tm.tcC0; tc = p++; mx = q++; }\n")]
O3 = [(W3S, "    { SfdMpvTc *p = &hn->tm.tcC0; SfdMpvTc *q = &hn->tm.tc68; tc = p++; mx = q++; }\n")]
O4 = [("    s32 on;\n    SfdMpvTc *tc;\n    SfdMpvTc *mx;\n", "    s32 on;\n    SfdMpvTc *mx;\n    SfdMpvTc *tc;\n")]
O5 = [("    s32 used;\n    s32 err;\n", "    s32 err;\n    s32 used;\n")]
O6 = [("    s32 on;\n    SfdMpvTc *tc;\n    SfdMpvTc *mx;\n", "    SfdMpvTc *tc;\n    SfdMpvTc *mx;\n    s32 on;\n")]
O7 = [("    SfdMpvTc *tc;\n    SfdMpvTcv v;\n    s32 a;\n    s32 c;\n    s32 b;\n    s32 k;\n    { SfdMpvTc *p = &hn->tm.tc68; tc = p++; }", "    SfdMpvTcv v;\n    s32 a;\n    s32 c;\n    s32 b;\n    s32 k;\n    SfdMpvTc *tc;\n    { SfdMpvTc *p = &hn->tm.tc68; tc = p++; }")]
REPL = {"gh": GH, "o1": GH + O1, "o2": GH + O2, "o3": GH + O3, "o4": GH + O4, "o5": GH + O5, "o6": GH + O6, "o7": GH + O7}
O8 = [(W3S, "    {\n        SfdMpvTc *p;\n        SfdMpvTc *q;\n        q = &hn->tm.tc68;\n        p = &hn->tm.tcC0;\n        mx = q++;\n        tc = p++;\n    }\n")]
O9 = [(W3S, "    { SfdMpvTc *q = &hn->tm.tc68; mx = q++; }\n    { SfdMpvTc *p = &hn->tm.tcC0; tc = p++; }\n")]
O10 = [(W3S, "    { SfdMpvTc *p = &hn->tm.tcC0; tc = p++; }\n    { SfdMpvTc *q = &hn->tm.tc68; mx = q++; }\n")]
REPL = {"o8": GH + O8, "o9": GH + O9, "o10": GH + O10, "o9b": GH + O9 + O4, "o8b": GH + O8 + O4}
GI = GH + O8
DECLS = """    s32 used;
    s32 err;
    s32 seq;
    s32 (*fn)(void *obj, s32 w, s32 h);
    void *obj;
    s32 type;
    s32 last;
    void (*cb)(void *obj, u8 *data, s32 len);
    void *arg;
    u8 *p;
    s32 nw;
    SfdMpvWork *w2;
    s64 pts;
    s64 d;
    s64 e;
    s64 t;
    s32 id;
    SfdMpvPtsRec pk;
    s32 rt;
    s32 tref;
    s32 k;
    s32 on;
    SfdMpvTc *tc;
    SfdMpvTc *mx;
    SfdMpvTcv v2;
    SfdMpvTcv v3;
    s32 b2;
    s32 a2;
    s32 b;
    s32 a;
    s32 x;
    s32 uv;
    s32 u;
    s32 st;
    s32 m;
    SfdMpvSeq *sq;
"""
def mv(name, after):
    lines = DECLS.splitlines(True)
    src = [l for l in lines if l.strip().endswith(name + ";")][0]
    lines.remove(src)
    if after is None:
        lines.insert(0, src)
    else:
        i = [j for j, l in enumerate(lines) if l.strip().endswith(after + ";")][0]
        lines.insert(i + 1, src)
    return [(DECLS, "".join(lines))]
REPL = {}
for nm in ["sq", "on", "err", "used", "w2", "tc", "mx", "m", "seq", "nw"]:
    for af in [None, "used", "err", "seq", "p", "nw", "w2", "k", "on", "mx", "st", "m", "sq"]:
        if af == nm:
            continue
        REPL["%s_%s" % (nm, af or "first")] = GI + mv(nm, af)
TAIL_BODY = """    sq = &hn->seq;
    w2 = hn->work;
    if (sq->x10 != 0) {
        return 0;
    }
    if (fn_803D7DE8(mpv, &st) != 0) {
        return fn_803F1478(hn, 0xFF000F16);
    }
    fn_803D7D20(mpv, &u, &uv, &x);
    if (fn_803FC0D8(hn, 0x3C) == 0) {
        w2->x114 = 0;
    } else {
        m = fn_803EF488(hn, 1);
        if (x == -1) {
            x = u;
        }
        w2->x114 = (x < m) ? x : m;
    }
    SfdMpvSetInfo(hn, ck, st);
    return SfdMpvSetSeq(hn, sq, pic, st, u);
"""
DROP = [("    s32 x;\n    s32 uv;\n    s32 u;\n    s32 st;\n    s32 m;\n    SfdMpvSeq *sq;\n", "")]
def tail(decl):
    fn = "static inline s32 SfdMpvSetHdr(SfdMpvHn *hn, SfdChunk *ck, SfdMpvPic *pic, void *mpv) {\n" + decl + TAIL_BODY + "}\n\n"
    return DROP + [(TAIL_BODY, "    return SfdMpvSetHdr(hn, ck, pic, mpv);\n"), (SIG, fn + SIG)]
TD = {"t1": "    SfdMpvSeq *sq;\n    SfdMpvWork *w2;\n    s32 st;\n    s32 u;\n    s32 uv;\n    s32 x;\n    s32 m;\n",
      "t2": "    SfdMpvWork *w2;\n    SfdMpvSeq *sq;\n    s32 st;\n    s32 u;\n    s32 uv;\n    s32 x;\n    s32 m;\n",
      "t3": "    s32 st;\n    s32 u;\n    s32 uv;\n    s32 x;\n    s32 m;\n    SfdMpvSeq *sq;\n    SfdMpvWork *w2;\n",
      "t4": "    s32 st;\n    s32 u;\n    s32 uv;\n    s32 x;\n    s32 m;\n    SfdMpvWork *w2;\n    SfdMpvSeq *sq;\n",
      "t5": "    s32 x;\n    s32 uv;\n    s32 u;\n    s32 st;\n    s32 m;\n    SfdMpvWork *w2;\n    SfdMpvSeq *sq;\n"}
REPL = {k: GI + tail(v) for k, v in TD.items()}
REPL["gi"] = GI
GJ = GI + tail(TD["t1"])
ON_BODY = """    on = fn_803FC0D8(hn, 0x34);
    if (on == 0) {
        if (d >= 0 || pic->x30 == 0 || (s8)pic->b[3] != 0 || (nw != 0 && SfdMpvTcOut(hn) != 0)) {
            fn_803FC178(hn, 0x34, 1);
            on = 1;
        }
    }
    if (on == 1) {
        fn_803F5858(hn, pic, d, nw);
    }
"""
def onin(decl, call="    SfdMpvChkOn(hn, pic, d, nw);\n", sig="static inline void SfdMpvChkOn(SfdMpvHn *hn, SfdMpvPic *pic, s64 d, s32 nw) {\n"):
    fn = sig + decl + ON_BODY + "}\n\n"
    return [("    s32 on;\n", ""), (ON_BODY, call), (SIG, fn + SIG)]
REPL = {"gj": GJ, "n1": GJ + onin("    s32 on;\n"),
        "n2": GJ + onin("    s32 on;\n", "    SfdMpvChkOn(hn, pic, d, w->x110);\n"),
        "n3": GJ + onin("    s32 on;\n", "    SfdMpvChkOn(hn, pic, nw, d);\n", "static inline void SfdMpvChkOn(SfdMpvHn *hn, SfdMpvPic *pic, s32 nw, s64 d) {\n")}
GK = GJ + onin("    s32 on;\n", "    SfdMpvChkOn(hn, pic, d, w->x110);\n")
DEC_BODY = """    used = fn_803C9A7C(sj, 0, 1);
    *res = fn_803D9580(mpv, sj);
    used = fn_803C9A7C(sj, 0, 1) - used;
    switch (*res) {
    case 0:
        err = 0;
        break;
    case -2:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -2);
        }
        break;
    case -3:
        if (used > 0) {
            err = 0;
        } else {
            err = fn_803F1478(hn, -3);
        }
        break;
    default:
        err = fn_803F1478(hn, 0xFF000F04);
        break;
    }
    fn_803EF370(hn, hn->x1FC8, used);
    hn->x9A8 += used;
"""
def dec(decl, call, drop=True, ret="    return err;\n"):
    fn = "static inline s32 SfdMpvDecHdr(SfdMpvHn *hn, void *mpv, SfdSj *sj, s32 *res) {\n" + decl + DEC_BODY + ret + "}\n\n"
    r = [(DEC_BODY + "    if (err != 0) {\n", call), (SIG, fn + SIG)]
    if drop:
        r = [("    s32 used;\n", "")] + r
    return r
REPL = {"gk": GK,
        "u1": GK + dec("    s32 used;\n    s32 err;\n", "    err = SfdMpvDecHdr(hn, mpv, sj, res);\n    if (err != 0) {\n"),
        "u2": GK + dec("    s32 err;\n    s32 used;\n", "    err = SfdMpvDecHdr(hn, mpv, sj, res);\n    if (err != 0) {\n"),
        "u3": GK + dec("    s32 used;\n    s32 err;\n", "    if ((err = SfdMpvDecHdr(hn, mpv, sj, res)) != 0) {\n"),
        "u4": GK + dec("    s32 err;\n    s32 used;\n", "    if ((err = SfdMpvDecHdr(hn, mpv, sj, res)) != 0) {\n"),
        "u5": GK + [("    used = fn_803C9A7C(sj, 0, 1);\n    *res = fn_803D9580(mpv, sj);\n    used = fn_803C9A7C(sj, 0, 1) - used;\n",
                     "    k = fn_803C9A7C(sj, 0, 1);\n    *res = fn_803D9580(mpv, sj);\n    used = fn_803C9A7C(sj, 0, 1) - k;\n")],
        "u6": GK + [("    s32 used;\n    s32 err;\n", "    s32 err;\n    s32 used;\n")],
        }
def dec(decl, call, drop=True, ret="    return err;\n"):
    fn = "static inline s32 SfdMpvDecHdr(SfdMpvHn *hn, void *mpv, SfdSj *sj, s32 *res) {\n" + decl + DEC_BODY + ret + "}\n\n"
    r = [(DEC_BODY + "    if (err != 0) {\n", call), (SIG, fn + SIG)]
    if drop:
        r = [("    SfdMpvPic *pic = &w->pic;\n    s32 used;\n", "    SfdMpvPic *pic = &w->pic;\n")] + r
    return r
REPL = {"gk": GK,
        "u1": GK + dec("    s32 used;\n    s32 err;\n", "    err = SfdMpvDecHdr(hn, mpv, sj, res);\n    if (err != 0) {\n"),
        "u2": GK + dec("    s32 err;\n    s32 used;\n", "    err = SfdMpvDecHdr(hn, mpv, sj, res);\n    if (err != 0) {\n"),
        "u3": GK + dec("    s32 used;\n    s32 err;\n", "    if ((err = SfdMpvDecHdr(hn, mpv, sj, res)) != 0) {\n"),
        "u4": GK + dec("    s32 err;\n    s32 used;\n", "    if ((err = SfdMpvDecHdr(hn, mpv, sj, res)) != 0) {\n"),
        }
U1 = GK + dec("    s32 used;\n    s32 err;\n", "    err = SfdMpvDecHdr(hn, mpv, sj, res);\n    if (err != 0) {\n")
def without(lst, rm):
    return [x for x in lst if x not in rm]
REPL = {"u1": U1,
        "va": without(U1, INF2) + INF1,
        "vb": without(U1, IDa),
        "vc": without(U1, W1),
        "vd": without(U1, W2),
        "ve": without(U1, O8 + W3b) + MX,
        "vf": without(U1, K),
        "vg": without(U1, X2),
        "vh": without(U1, L3),
        "vi": without(U1, TCO),
        }

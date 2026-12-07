import importlib.util, os
spec = importlib.util.spec_from_file_location("b", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_mpv_w53c2b.py"))
b = importlib.util.module_from_spec(spec); spec.loader.exec_module(b)
SCORE = ["fn_803F3564"]
ANCH = b.ANCH
NX = "const SfdTrnIf lbl_805186D0 = {\n"
GI = {
 "r1": """static inline SfdMpvFrmInfo *SfdMpvGetFrmInfoX(SfdMpvHn *hn, SfdMpvWork *w) {
    SfdMpvFrmInfo *r;
    if (hn->frm == NULL) {
        return NULL;
    }
    if (w->x088 > 0) {
        return NULL;
    }
    r = &hn->frm->info;
    return r;
}

""",
 "r2": """static inline SfdMpvFrmInfo *SfdMpvGetFrmInfoX(SfdMpvHn *hn, SfdMpvWork *w) {
    SfdMpvFrmInfo *r = NULL;
    if (hn->frm != NULL && w->x088 <= 0) {
        r = &hn->frm->info;
    }
    return r;
}

""",
 "r3": """static inline SfdMpvFrmInfo *SfdMpvGetFrmInfoX(SfdMpvHn *hn, SfdMpvWork *w) {
    SfdMpvFrmHdr *f = hn->frm;
    if (f == NULL) {
        return NULL;
    }
    if (w->x088 > 0) {
        return NULL;
    }
    return &f->info;
}

""",
}
TK = {
 "X": "        SfdMpvTakeX(hn, info, &rec);\n",
 "W": "        SfdMpvTakeW(hn, info, &rec);\n",
}
INLW = """static inline void SfdMpvTakeW(SfdMpvHn *hn, SfdMpvFrmInfo *info, SfdMpvRec *rec) {
    s32 dummy;
    u8 *p = info->data;
    hn->tm.tc3c = info->tc;
    rec->data = p;
    rec->len = info->len;
}

"""
REPL = {}
for g, gi in GI.items():
    for t, tk in TK.items():
        for pr in ["opt_propagation"]:
            REPL[g + t] = [(ANCH, b.INL + INLW + gi + "#pragma %s off\n" % pr + ANCH), (b.OLD, "        mpv = w->mpv;\n" + tk), (NX, "#pragma %s reset\n" % pr + NX),
                           ("    info = SfdMpvGetFrmInfo(hn, w);\n    if (info == NULL) {\n        err = 0;\n    } else if (info->valid", "    info = SfdMpvGetFrmInfoX(hn, w);\n    if (info == NULL) {\n        err = 0;\n    } else if (info->valid")]
for t, tk in TK.items():
    REPL["r0" + t] = [(ANCH, b.INL + INLW + "#pragma opt_propagation off\n" + ANCH), (b.OLD, "        mpv = w->mpv;\n" + tk), (NX, "#pragma opt_propagation reset\n" + NX)]

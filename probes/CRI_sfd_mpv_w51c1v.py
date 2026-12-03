SCORE = ["fn_803F47F4"]
OLD = """        fn_803F8F4C(hn, 0);
        fr->tc = hn->tm.tcC0;
        SfdMpvFrmTime(hn, fr);
"""
ANCH = "s32 fn_803F47F4(SfdMpvHn *hn, void *sj) {\n"
INL = """static inline void SfdMpvFrmSetX(SfdMpvHn *hn, SfdMpvFrm *fr) {
    fr->tc = hn->tm.tcC0;
    SfdMpvFrmTime(hn, fr);
}

static inline void SfdMpvFrmSetY(SfdMpvHn *hn, SfdMpvFrm *fr) {
    fr = fr;
    fr->tc = hn->tm.tcC0;
    SfdMpvFrmTime(hn, fr);
}

static inline void SfdMpvFrmSetZ(SfdMpvHn *hn, SfdMpvFrm *fr) {
    fr->tc = hn->tm.tcC0;
    fr->x03C = fr->tc.x28;
    fr->x038 = hn->tm.x164 + (fr->tc.x24 - hn->tm.tc118.x24);
    fr->x04C = fr->tc.x24;
    fr->x050 = fr->tc.x24 + hn->tm.x164;
    if (hn->tm.x284 < fr->x038) {
        hn->tm.x284 = fr->x038;
        hn->tm.x288 = fr->x03C;
    }
}

"""
V = {
    "x": "        fn_803F8F4C(hn, 0);\n        SfdMpvFrmSetX(hn, fr);\n",
    "y": "        fn_803F8F4C(hn, 0);\n        SfdMpvFrmSetY(hn, fr);\n",
    "z": "        fn_803F8F4C(hn, 0);\n        SfdMpvFrmSetZ(hn, fr);\n",
    "l": "        fn_803F8F4C(hn, 0);\n        {\n            SfdMpvFrm *f = fr;\n            f->tc = hn->tm.tcC0;\n            SfdMpvFrmTime(hn, f);\n        }\n",
}
REPL = {k: [(ANCH, INL + ANCH), (OLD, v)] for k, v in V.items()}

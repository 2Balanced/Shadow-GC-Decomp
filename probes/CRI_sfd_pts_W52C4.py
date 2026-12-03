SCORE = ["fn_803FB4C0"]
OLD = open("src/CRI/sfd_pts.c", encoding="utf-8").read().replace("\r\n", "\n")
_s = OLD.index("s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {")
_e = OLD.index("\n}\n", _s) + 3
F0 = OLD[_s:_e]
INL1 = "static inline SfdHn *PtsQ(SfdHn *hn, s32 idx) {\n    return (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));\n}\n\n"
INL2 = "static inline SfdHn *PtsQ(SfdHn *hn, s32 idx) {\n    SfdHn *q = (SfdHn *)((u8 *)hn + idx * sizeof(SfdPts));\n    return q;\n}\n\n"
REPL = {}
REPL["base"] = []
REPL["q1"] = [(F0, INL1 + F0.replace("SFD_PTS(hn, idx)", "PtsQ(hn, idx)->pts[0]"))]
REPL["q2"] = [(F0, INL2 + F0.replace("SFD_PTS(hn, idx)", "PtsQ(hn, idx)->pts[0]"))]
F3 = F0.replace("SFD_PTS(hn, idx)", "q->pts[0]").replace("    u32 size;\n\n", "    u32 size;\n    SfdHn *q;\n\n").replace("    out->t = -1;\n", "    out->t = -1;\n    q = PtsQ(hn, idx);\n")
REPL["q3"] = [(F0, INL1 + F3)]
REPL["q4"] = [(F0, INL2 + F3)]
F5 = F3.replace("    out->t = -1;\n    q = PtsQ(hn, idx);\n", "    q = PtsQ(hn, idx);\n    out->t = -1;\n")
REPL["q5"] = [(F0, INL1 + F5)]
REPL["q6"] = [(F0, INL2 + F5)]
# body as an inline taking the queue
BODY = F0.replace("s32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {", "static inline s32 PtsTake(SfdHn *q, u32 pos, SfdPtsRec *out) {").replace("SFD_PTS(hn, idx)", "q->pts[0]")
REPL["b1"] = [(F0, BODY + "\ns32 fn_803FB4C0(SfdHn *hn, s32 idx, u32 pos, SfdPtsRec *out) {\n    return PtsTake((SfdHn *)((u8 *)hn + idx * sizeof(SfdPts)), pos, out);\n}\n")]

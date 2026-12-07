SCORE = ["fn_803EF8B8", "fn_803EFA14"]
OLD = open("src/CRI/sfd_sj.c", encoding="utf-8").read().replace("\r\n", "\n")
CLR = """    out->c1.data = NULL;
    out->c1.len = 0;
    out->c2.data = NULL;
    out->c2.len = 0;
    out->x10 = 0;
    out->x14 = 0;
    out->x18 = 0;
"""
assert OLD.count(CLR) == 2, OLD.count(CLR)
INL = """static inline void SfdSjInfoClear(SfdSjInfo *out) {
""" + CLR + """}

"""
FA = "s32 fn_803EFA14(SfdSjHn *hn, s32 i, SfdSjInfo *out) {"
REPL = {"base": []}
REPL["a"] = [(CLR, "    SfdSjInfoClear(out);\n"), (FA, INL + FA)]
REPL["b"] = [("SfdSjInfo *out) {\n    SfdSjHn *h", "SfdSjInfo *const out) {\n    SfdSjHn *h")]
REPL["c"] = [(CLR, CLR.replace("= NULL;", "= (void *)z;").replace("= 0;", "= z;")), ("SfdSjInfo *out) {\n    SfdSjHn *h", "SfdSjInfo *out) {\n    s32 z = 0;\n    SfdSjHn *h")]
REPL["d"] = [("SfdSjInfo *out) {\n    SfdSjHn *h", "SfdSjInfo *info) {\n    SfdSjInfo *out = info;\n    SfdSjHn *h")]
SW = [("    SfdSj *sj;\n    SfdChunk c1;\n    SfdChunk c2;\n    out->c1.data", "    SfdSj *sj;\n    SfdChunk c2;\n    SfdChunk c1;\n    out->c1.data")]
FW = [("    out->c1 = c1;\n    out->c2 = c2;\n", "    out->c1.data = c1.data;\n    out->c1.len = c1.len;\n    out->c2.data = c2.data;\n    out->c2.len = c2.len;\n")]
REPL["s"] = SW
REPL["sf"] = SW + FW
for k in ["a", "b", "c", "d"]:
    REPL[k + "sf"] = REPL[k] + SW + FW
for k in list(REPL):
    if k in ("base",):
        continue
    REPL[k] = REPL[k] + REPL[k]  # apply each replacement twice (two functions)
REPL["a"] = [(CLR, "    SfdSjInfoClear(out);\n"), (CLR, "    SfdSjInfoClear(out);\n"), (FA, INL + FA)]
REPL["asf"] = REPL["a"] + SW + FW + SW + FW
SF = SW + FW + SW + FW
VP = [("SfdSjInfo *out) {\n    SfdSjHn *h", "void *info) {\n    SfdSjInfo *out = (SfdSjInfo *)info;\n    SfdSjHn *h")] * 2
REPL["v"] = SF + VP
VP2 = [("SfdSjInfo *out) {\n    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdSj *sj;\n", "void *info) {\n    SfdSjHn *h = (SfdSjHn *)((u8 *)hn + i * sizeof(SfdTrnEnt));\n    SfdSj *sj;\n    SfdSjInfo *out = (SfdSjInfo *)info;\n")] * 2
REPL["v2"] = SF + VP2

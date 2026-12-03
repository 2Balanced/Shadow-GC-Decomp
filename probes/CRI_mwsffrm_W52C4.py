SCORE = ["fn_804026E8"]
VID = "    if (fn_80401D54(sfh, &vid) != 1 || vid != 1) {\n"
REPL = {}
REPL["base"] = []
REPL["rvid"] = [(VID, "    ok = fn_80401D54(sfh, &vid);\n    if (ok != 1 || vid != 1) {\n"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    Sint32 ok;\n")]
REPL["rvid2"] = [(VID, "    ok = fn_80401D54(sfh, &vid);\n    if (ok != 1 || vid != 1) {\n"),
                ("    Sint32 vid;\n", "    Sint32 ok;\n    Sint32 vid;\n")]
REPL["rvid3"] = [(VID, "    ok = fn_80401D54(sfh, &vid);\n    if (ok != 1 || vid != 1) {\n"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    Sint32 ok;\n"),
                ("    if (fn_8040102C(sfh, &tr) != 1) {", "    ok = fn_8040102C(sfh, &tr);\n    if (ok != 1) {")]
REPL["rvid4"] = [(VID, "    ok = fn_80401D54(sfh, &vid);\n    if (ok != 1 || vid != 1) {\n"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    Sint32 ok;\n"),
                ("    Sint32 gopTop;\n", ""), ("    Sint32 tmpRef;\n", "    Sint32 gopTop;\n    Sint32 tmpRef;\n")]
REPL["vtmp"] = [(VID, "    if (fn_80401D54(sfh, &vid) != 1 || (ok = vid) != 1) {\n"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    Sint32 ok;\n")]
REPL["sfhcopy"] = [("    sfh = fn_80401FEC(buf, len);\n    if (sfh == NULL) {", "    p = fn_80401FEC(buf, len);\n    sfh = p;\n    if (sfh == NULL) {"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    void *p;\n")]
REPL["endinl"] = [("    ply->hdrIdx = ply->hdrIdx % 8;\n    fn_80401FC0(sfh);\n", "    ply->hdrIdx = ply->hdrIdx % 8;\n    fn_80401FC0(mwsffrm_Id(sfh));\n"),
                ("void fn_804026E8(MwPly *ply, void *buf, Sint32 len) {\n", "static inline void *mwsffrm_Id(void *p) { return p; }\nvoid fn_804026E8(MwPly *ply, void *buf, Sint32 len) {\n")]
REPL["modtmp"] = [("    ply->hdrIdx++;\n    ply->hdrIdx = ply->hdrIdx % 8;\n", "    n = ply->hdrIdx + 1;\n    ply->hdrIdx = n;\n    ply->hdrIdx = n % 8;\n"),
                ("    Sint32 idx;\n", "    Sint32 idx;\n    Sint32 n;\n")]

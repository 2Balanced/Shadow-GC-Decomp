SCORE = ["fn_803F770C"]
C0 = "    code = 0;\n    SFD_MPV_FIND(si, 0xCE, tmp1"
C0N = "    SFD_MPV_FIND(si, 0xCE, tmp1"
SJ = "    sj = hn->x1FC8;\n    *len = 0;\n    *pcode = 0;\n    *more = 0;\n    if ((err = fn_803EF8B8(hn, sj, &si)) != 0) {\n        return err;\n    }\n    if (si.c1.len == 0) {\n        return 0;\n    }\n"
REPL = {"base": []}
REPL["top"] = [(C0, C0N), (SJ, "    code = 0;\n" + SJ)]
REPL["afsj"] = [(C0, C0N), (SJ, SJ.replace("    sj = hn->x1FC8;\n", "    sj = hn->x1FC8;\n    code = 0;\n"))]
REPL["afmore"] = [(C0, C0N), (SJ, SJ.replace("    *more = 0;\n", "    *more = 0;\n    code = 0;\n"))]
REPL["aferr"] = [(C0, C0N), (SJ, SJ.replace("    }\n    if (si.c1.len", "    }\n    code = 0;\n    if (si.c1.len"))]
REPL["init"] = [(C0, C0N), ("    u32 code;\n    u32 c;\n", "    u32 code = 0;\n    u32 c;\n")]
REPL["pc"] = [(SJ, SJ.replace("    *pcode = 0;\n", "    *pcode = code = 0;\n")), (C0, C0N)]

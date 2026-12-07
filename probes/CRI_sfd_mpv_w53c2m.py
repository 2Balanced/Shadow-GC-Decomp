import re, importlib.util, os
spec = importlib.util.spec_from_file_location("l", os.path.join(os.path.dirname(os.path.abspath(__file__)), "CRI_sfd_mpv_w53c2l.py"))
l = importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
SCORE = ["fn_803F7368"]
KB = l.REPL["k_i"][0]
DECL = ["    u32 c;\n", "    u32 t;\n", "    u8 *pos;\n", "    s32 n1;\n", "    s32 n2;\n", "    s32 lim;\n", "    u8 *p;\n", "    s32 i;\n"]
HEAD = l.START + "    u8 buf[4];\n    u8 tmp3[8];\n    u8 tmp4[8];\n"
OLD = HEAD + "    s32 k;\n" + "".join(DECL)
REPL = {"base": [KB, (OLD, HEAD + "".join(DECL))]}
for mv in ["    u8 *p;\n", "    u8 *pos;\n", "    s32 lim;\n", "    s32 i;\n"]:
    rest = [d for d in DECL if d != mv]
    for k in range(len(DECL)):
        d = rest[:k] + [mv] + rest[k:]
        if d == DECL:
            continue
        REPL["%s%d" % (mv.split()[-1].strip("*;"), k)] = [KB, (OLD, HEAD + "".join(d))]

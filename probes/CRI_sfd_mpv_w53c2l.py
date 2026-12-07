import re
SCORE = ["fn_803F7368"]
START = "s32 fn_803F7368(SfdSjInfo *si, u32 code, u8 *q) {\n"
KB = """        k = (q + 4) - (si->c1.data + si->c1.len);
        if (k > 0) {
            if (k > si->c2.len) {
                return 1;
            }
            memcpy(buf, q, 4 - k);
            memcpy(buf + 4 - k, si->c2.data, k);
"""
REPL = {}
for v in ["i", "lim", "n1", "n2", "t", "c"]:
    kb = re.sub(r"\bk\b", v, KB)
    if v in ("t", "c"):
        kb = kb.replace("(%s > 0)" % v, "((s32)%s > 0)" % v).replace("(%s > si->c2.len)" % v, "((s32)%s > si->c2.len)" % v)
    REPL["k_" + v] = [(KB, kb)]
    REPL["k_%s_noK" % v] = [(KB, kb), (START + "    u8 buf[4];\n    u8 tmp3[8];\n    u8 tmp4[8];\n    s32 k;\n", START + "    u8 buf[4];\n    u8 tmp3[8];\n    u8 tmp4[8];\n")]

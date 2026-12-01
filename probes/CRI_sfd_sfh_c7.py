A = """    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];
    code <<= 8;
    code |= buf[2];
    code <<= 8;
    code |= buf[3];
    if (code != 0x1BF) {
        code = (buf[-2] << 8) | buf[-1];
        code <<= 8;
        code |= buf[0];
        code <<= 8;
        code |= buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
SCORE = ["fn_803F11A4"]
V = {}
V["p1"] = """    p = buf - 6;
    len += 6;
    code = (buf[-6] << 8) | p[1];
    code <<= 8;
    code |= p[2];
    code <<= 8;
    code |= p[3];
    if (code != 0x1BF) {
        code = (p[-2] << 8) | p[-1];
        code <<= 8;
        code |= p[0];
        code <<= 8;
        code |= p[1];
        p -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }
    buf = p;"""
V["p2"] = """    p = buf;
    buf -= 6;
    len += 6;
    code = (*p[-6] << 8);
"""
V["sh"] = """    buf -= 6;
    len += 6;
    code = (buf[0] << 24) | (buf[1] << 16) | (buf[2] << 8) | buf[3];
    if (code != 0x1BF) {
        code = (buf[-2] << 24) | (buf[-1] << 16) | (buf[0] << 8) | buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
V["lp"] = """    buf -= 6;
    len += 6;
    code = *buf;
    code = (code << 8) | buf[1];
    code = (code << 8) | buf[2];
    code = (code << 8) | buf[3];
    if (code != 0x1BF) {
        code = buf[-2];
        code = (code << 8) | buf[-1];
        code = (code << 8) | buf[0];
        code = (code << 8) | buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
V["lp2"] = """    code = *(buf -= 6);
    len += 6;
    code = (code << 8) | buf[1];
    code = (code << 8) | buf[2];
    code = (code << 8) | buf[3];
    if (code != 0x1BF) {
        code = buf[-2];
        code = (code << 8) | buf[-1];
        code = (code << 8) | buf[0];
        code = (code << 8) | buf[1];
        buf -= 2;
        len += 2;
        if (code != 0x1BF) {
            return 0;
        }
    }"""
REPL = {}
DECL = ("    s32 code;\n    *out = 0;", "    s32 code;\n    u8 *p;\n    *out = 0;")
NL = chr(10)
V["p3"] = A.replace("buf", "p").replace("    p -= 6;", "    p = buf - 6;") + NL + "    buf = p;"
P0 = ("s32 fn_803F11A4(SfdHdrHn *hn,", "#pragma opt_propagation off" + NL + "s32 fn_803F11A4(SfdHdrHn *hn,")
P1 = ("    return 1;" + NL + "}" + NL + NL + "static inline", "    return 1;" + NL + "}" + NL + "#pragma opt_propagation reset" + NL + NL + "static inline")
REPL["prop"] = [P0, P1]
for k, v in V.items():
    if k == "p2":
        continue
    REPL[k] = [DECL, (A, v)]
REPL["p3prop"] = REPL["p3"] + [P0, P1]
H = """    buf -= 6;
    len += 6;
    code = (buf[0] << 8) | buf[1];"""
REPL["c1a"] = [(H, """    code = (*(buf -= 6) << 8) | buf[1];
    len += 6;""")]
REPL["c1b"] = [(H, """    len += 6;
    code = (*(buf -= 6) << 8) | buf[1];""")]
REPL["c1c"] = [(H, """    code = buf[-6] << 8;
    buf -= 6;
    len += 6;
    code |= buf[1];""")]
REPL["c1d"] = [(H, """    code = buf[-6];
    buf -= 6;
    len += 6;
    code = (code << 8) | buf[1];""")]
REPL["c1e"] = [(H, """    len += 6;
    code = (buf[-6] << 8) | (buf -= 6)[1];""")]
for k in ("c1a", "c1b", "c1c", "c1d", "c1e"):
    REPL[k + "P"] = REPL[k] + [P0, P1]
REPL["int1"] = [("    buf -= 6;\n    len += 6;\n    code = (buf[0]", "    buf = (u8 *)((s32)buf - 6);\n    len += 6;\n    code = (buf[0]")]
REPL["int2"] = REPL["int1"] + [("        buf -= 2;\n        len += 2;\n        if", "        buf = (u8 *)((s32)buf - 2);\n        len += 2;\n        if")]
REPL["int3"] = [("    buf -= 6;\n    len += 6;\n    code = (buf[0]", "    buf = (u8 *)((u32)buf - 6);\n    len += 6;\n    code = (buf[0]")]
REPL["loop"] = [DECL, ("    s32 code;\n", "    s32 code;\n    s32 i;\n"), (A, """    buf -= 6;
    len += 6;
    for (i = 0; i < 2; i++) {
        code = (buf[0] << 8) | buf[1];
        code <<= 8;
        code |= buf[2];
        code <<= 8;
        code |= buf[3];
        if (code == 0x1BF) {
            break;
        }
        buf -= 2;
        len += 2;
    }
    if (i >= 2) {
        return 0;
    }""")]
REPL["u32"] = [("    s32 code;\n    *out", "    u32 code;\n    *out")]
REPL["plus"] = [(A, A.replace(") | buf[", ") + buf[").replace("code |= ", "code += "))]
REPL["blk"] = [(A, A.replace("    buf -= 6;\n    len += 6;\n", "    buf -= 6;\n    len += 6;\n    {\n").replace("            return 0;\n        }\n    }", "            return 0;\n        }\n    }\n    }"))]

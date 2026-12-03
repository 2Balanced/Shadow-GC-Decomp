NL = chr(10)
OLD = """                code <<= rsize;
                rsize = mv->f - 1 - t;
                if (code > 0) {
                    code -= rsize;
                } else {
                    code += rsize;
                }
"""
OLDN = """        n = (t >> 8) & 0xFF;
        pos += n;
        if (pos >= 32) {
            pos -= 32;
            cur = next << pos;
            next = *ptr++;
        } else {
            cur <<= n;
        }
"""
SK = """        BR_SKIP((t >> 8) & 0xFF);
"""
SK3 = """        BR_SKIP((u8)(t >> 8));
"""
DN = "    s32 code;" + NL + "    s32 n;" + NL + "    s32 t;" + NL
DN2 = "    s32 code;" + NL + "    s32 t;" + NL
V = {
    "a": """                n = mv->f;
                code <<= rsize;
                rsize = n - 1 - t;
                if (code > 0) {
                    code -= rsize;
                } else {
                    code += rsize;
                }
""",
    "b": """                t = mv->f - 1 - t;
                code <<= rsize;
                if (code > 0) {
                    code -= t;
                } else {
                    code += t;
                }
""",
    "c": """                rsize = (code <<= rsize, mv->f - 1 - t);
                if (code > 0) {
                    code -= rsize;
                } else {
                    code += rsize;
                }
""",
    "d": """                if ((code <<= rsize) > 0) {
                    code -= mv->f - 1 - t;
                } else {
                    code += mv->f - 1 - t;
                }
""",
    "e": """                n = mv->f - 1;
                code <<= rsize;
                rsize = n - t;
                if (code > 0) {
                    code -= rsize;
                } else {
                    code += rsize;
                }
""",
}
REPL = {}
for k, v in V.items():
    REPL[k] = [(OLD, v)]
    if "n =" not in v:
        REPL[k + "sk3"] = [(OLD, v), (OLDN, SK3), (DN, DN2)]
        REPL[k + "sk"] = [(OLD, v), (OLDN, SK), (DN, DN2)]
SCORE = ["fn_803D642C"]
REPL = {}
for k, e in (("u", "(u8)((u32)t >> 8)"), ("m", "(u8)((t >> 8) & 0xFF)"), ("f", "(t & 0xFF00) >> 8"), ("uf", "(u32)(t & 0xFF00) >> 8"), ("s16", "(u8)((u16)t >> 8)"), ("x", "(u8)(t >> 8) & 0xFF")):
    REPL["b" + k] = [(OLD, V["b"]), (OLDN, "        BR_SKIP(%s);\n" % e), (DN, DN2)]
FN = "s32 fn_803D642C(MpvBits *br, MpvMotion *mv, s32 *out, s32 *pred) {"
ENDF = """    br->ptr = ptr;
    return ret;
}
"""
REPL = {}
for pr in ("opt_common_subs off", "opt_propagation off", "opt_lifetimes off", "opt_dead_assignments off", "opt_loop_invariants off"):
    nm = pr.split()[0][4:]
    for k, e in (("sk", "(t >> 8) & 0xFF"), ("n", None)):
        r = [(OLD, V["b"]), (FN, "#pragma " + pr + NL + FN), (ENDF, ENDF + "#pragma " + pr.split()[0] + " reset" + NL)]
        if e:
            r += [(OLDN, "        BR_SKIP(%s);\n" % e), (DN, DN2)]
        REPL[nm + "_" + k] = r

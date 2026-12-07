SCORE = ["fn_803F2528"]
Q0 = """    if (p[3] == 0xB3) {
        return 1;
    }
    return p[3] == 0xB8;"""
H0 = "static inline s32 SfdMpsIsSeqTop(u8 *p, s32 n) {\n"
B8 = "static inline s32 SfdMpsIsSeqEnd(u8 c) {\n    return c == 0xB8;\n}\n\n"
REPL = {"base": []}
REPL["a1"] = [(H0, B8 + H0), (Q0, Q0.replace("return p[3] == 0xB8;", "return SfdMpsIsSeqEnd(p[3]);"))]
PO = "#pragma opt_propagation off\n"
PR = "#pragma opt_propagation reset\n"
F0 = "s32 fn_803F2528(SfdMpsHn *hn, s32 a, u8 *buf, s32 len, s64 pts) {\n"
F1 = "    return fn_803F202C(hn, hn->sjv, buf, len, pts);\n}\n\nstatic inline s32 SfdMpsSend"
F1n = "    return fn_803F202C(hn, hn->sjv, buf, len, pts);\n}\n#pragma %s reset\n\nstatic inline s32 SfdMpsSend"
for pr in ("opt_propagation", "opt_common_subs", "opt_lifetimes", "opt_dead_assignments"):
    w = [(F0, "#pragma %s off\n" % pr + F0), (F1, F1n % pr)]
    REPL["a1_" + pr] = REPL["a1"] + w
    REPL["b_" + pr] = w
    REPL["c_" + pr] = w + [(Q0, "    c = p[3];\n    if (c == 0xB3) {\n        return 1;\n    }\n    return c == 0xB8;"), (H0, H0 + "    u8 c;\n")]
    REPL["d_" + pr] = w + [(Q0, "    if (p[3] == 0xB3) {\n        return 1;\n    }\n    c = p[3];\n    return c == 0xB8;"), (H0, H0 + "    u8 c;\n")]
REPL["d"] = [(Q0, "    if (p[3] == 0xB3) {\n        return 1;\n    }\n    c = p[3];\n    return c == 0xB8;"), (H0, H0 + "    u8 c;\n")]
REPL2 = {}
def prw(names):
    w0, w1 = "", ""
    for pr in names:
        w0 += "#pragma %s off\n" % pr
    return [(F0, w0 + F0), (F1, F1.replace("\n}\n\n", "\n}\n" + "".join("#pragma %s reset\n" % p for p in names) + "\n", 1))]
PRS = {"n": [], "p": ["opt_propagation"], "l": ["opt_lifetimes"], "pl": ["opt_propagation", "opt_lifetimes"]}
for ty in ("s32", "u32", "s16", "u16", "u8"):
    for li, last in (("u", "(u8)c == 0xB8"), ("m", "(c & 0xFF) == 0xB8")):
        for fi, first in (("c", "c == 0xB3"), ("u", "(u8)c == 0xB3"), ("p", "p[3] == 0xB3")):
            for pk, pv in PRS.items():
                REPL["t_%s_%s%s_%s" % (ty, fi, li, pk)] = prw(pv) + [(Q0, "    c = p[3];\n    if (%s) {\n        return 1;\n    }\n    return %s;" % (first, last)), (H0, H0 + "    %s c;\n" % ty)]

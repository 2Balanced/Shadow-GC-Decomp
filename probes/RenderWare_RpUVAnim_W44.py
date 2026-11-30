"""Wave 44, RenderWare/RpUVAnim: fn_804549DC (the eight-interpolator test whose retail copies step
the pointer): optimization levels and loop forms around the one function."""
SCORE = ["fn_804549DC"]
SIG = "s32 fn_804549DC(u32 *object) {"
HEAD = "    u32 *entry = (u32 *)((u8 *)object + uvAnimMaterialOffset);\n"
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "RenderWare", "RpUVAnim.c"), encoding="utf-8").read()
_a = _src.index(SIG); _e = _src.index("\n}\n", _a) + 3
FN = _src[_a:_e]
REPL = {"cur": []}
for n in (0, 1, 2, 3, 4):
    REPL["O%d" % n] = [(FN, "#pragma push\n#pragma optimization_level %d\n" % n + FN + "#pragma pop\n")]
LOOPS = {
    "for": "    s32 i;\n    for (i = 0; i < 8; i++) {\n        if (entry[2] != 0) return 1;\n        entry++;\n    }\n    return 0;\n",
    "dowhile": "    s32 i = 0;\n    do {\n        if (entry[2] != 0) return 1;\n        entry++;\n    } while (++i < 8);\n    return 0;\n",
    "idx": "    s32 i;\n    for (i = 0; i < 8; i++) {\n        if (entry[2 + i] != 0) return 1;\n    }\n    return 0;\n",
}
for k, body in LOOPS.items():
    f = SIG + "\n" + HEAD + body + "}\n"
    REPL["loop_" + k] = [(FN, f)]
    for n in (1, 2, 3):
        REPL["loop_%s_O%d" % (k, n)] = [(FN, "#pragma push\n#pragma optimization_level %d\n" % n + f + "#pragma pop\n")]
    REPL["loop_%s_size" % k] = [(FN, "#pragma push\n#pragma optimize_for_size on\n" + f + "#pragma pop\n")]
# level 1 keeps the steps; the last test must stay a branch
def o1(fn, n=1):
    return [(FN, "#pragma push\n#pragma optimization_level %d\n" % n + fn + "#pragma pop\n")]
TAIL = "    if (entry[2] != 0) return 1;\n    return 0;\n}\n"
assert FN.endswith(TAIL)
T = {
    "else": "    if (entry[2] != 0) {\n        return 1;\n    } else {\n        return 0;\n    }\n}\n",
    "eq": "    if (entry[2] == 0) return 0;\n    return 1;\n}\n",
    "goto": "    if (entry[2] != 0) goto found;\n    return 0;\nfound:\n    return 1;\n}\n",
    "var": "    if (entry[2] != 0) return 1;\n    entry++;\n    return 0;\n}\n",
    "tern": "    return entry[2] != 0 ? 1 : 0;\n}\n",
}
for k, t in T.items():
    REPL["O1_" + k] = o1(FN[:-len(TAIL)] + t)
def macro_fn(tail):
    body = "#define UVANIM_TEST(e) if ((e)[2] != 0) return 1\n" + SIG + "\n" + HEAD + "".join("    UVANIM_TEST(entry);\n    entry++;\n" for _ in range(7)) + tail
    return body
REPL["O1_loop_for"] = o1(SIG + "\n" + HEAD + LOOPS["for"] + "}\n")
REPL["O1_res"] = o1(SIG + "\n" + HEAD.replace("    u32", "    s32 result = 0;\n    u32") + "".join("    if (entry[2] != 0) goto found;\n    entry++;\n" for _ in range(7)) + "    if (entry[2] != 0) goto found;\n    return result;\nfound:\n    result = 1;\n    return result;\n}\n")

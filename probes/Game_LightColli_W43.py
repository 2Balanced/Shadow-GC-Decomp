"""Wave 43: fn_801EEB2C (retail: the pooled .data base in r4, colored ahead of the guards' strings,
the jump table and the case temporaries, which take r5; GC/2.7 gives the base r5). A survey of the
dtk assembly finds every other leaf label function with a pooled base in `lis r4; addi r5,r4` (as
GC/2.7 does here); this one is the only `lis r4; addi r4,r4`."""
import os

SCORE = ["fn_801EEB2C"]
_src = open(os.path.join(os.path.dirname(__file__), "..", "src", "Game", "LightColli.cpp"),
            encoding="utf-8").read()
SIG = 'extern "C" const char *fn_801EEB2C(UnkLabelQuery_800CBC20 *query) {\n'
_i = _src.index(SIG)
_j = _src.index("static GadgetParamDesc lbl_8053DED0[]")
FN = _src[_i:_j]
G = """    static const char *effectNumber = "EffectNumber";
    static const char *doNotUse = "DoNotUse";
"""
CHK = """    if (s_shape < 0 || s_shape > 2) {
        s_shape = 0;
    }
"""
Q = "    Query *q = reinterpret_cast<Query *>(query);\n"
SW = "    switch (q->index) {\n"
U3 = """    case 3: {
        bool unused = s_lightFlag == 0 || s_type == 2;
        if (unused) {
            return doNotUse;
        }
        return lights[q->value];
    }
"""
U5 = """    case 5: {
        bool unused = s_effectFlag == 0 || s_type == 2;
        if (unused) {
            return doNotUse;
        }
        return effectNumber;
    }
"""

# the whole body as an inline function the label function calls
_inl = FN.replace(SIG, "inline const char *LabelOf_(UnkLabelQuery_800CBC20 *query) {\n")
_inl += SIG + "    return LabelOf_(query);\n}\n\n"

# one result variable and breaks
_res = FN.replace(SW, "    const char *result = 0;\n" + SW)
for a, b in [
    ("        return types[q->value];\n", "        result = types[q->value];\n        break;\n"),
    ("        return shapes[s_shape];\n", "        result = shapes[s_shape];\n        break;\n"),
    ("        return lightFlags[q->value];\n", "        result = lightFlags[q->value];\n        break;\n"),
    ("        return effectFlags[q->value];\n", "        result = effectFlags[q->value];\n        break;\n"),
    ("        return scaleX[s_shape];\n", "        result = scaleX[s_shape];\n        break;\n"),
    ("        return scaleY[s_shape];\n", "        result = scaleY[s_shape];\n        break;\n"),
    ("        return scaleZ[s_shape];\n", "        result = scaleZ[s_shape];\n        break;\n"),
    ("    }\n    return 0;\n}", "    }\n    return result;\n}"),
]:
    _res = _res.replace(a, b)
_res = _res.replace(U3, """    case 3:
        if (s_lightFlag == 0 || s_type == 2) {
            result = doNotUse;
        } else {
            result = lights[q->value];
        }
        break;
""").replace(U5, """    case 5:
        if (s_effectFlag == 0 || s_type == 2) {
            result = doNotUse;
        } else {
            result = effectNumber;
        }
        break;
""")

REPL = {
    "base": [],
    "inl_body": [(FN, _inl)],
    "result_var": [(FN, _res)],
    "unused_top": [(SW, "    bool unused;\n" + SW),
                   ("        bool unused = s_lightFlag", "        unused = s_lightFlag"),
                   ("        bool unused = s_effectFlag", "        unused = s_effectFlag")],
    "unused_top2": [(CHK, "    bool unused;\n" + CHK),
                    ("        bool unused = s_lightFlag", "        unused = s_lightFlag"),
                    ("        bool unused = s_effectFlag", "        unused = s_effectFlag")],
    "shape_local": [(CHK, """    int shape = s_shape;
    if (shape < 0 || shape > 2) {
        s_shape = 0;
    }
""")],
    "q_static_after": [(G + Q, Q + G)],
    "two_unused": [("        bool unused = s_effectFlag", "        bool unused2 = s_effectFlag"),
                   ("        if (unused) {\n            return doNotUse;\n        }\n        return effectNumber;",
                    "        if (unused2) {\n            return doNotUse;\n        }\n        return effectNumber;")],
}

REPL.update({
    "p_cse_off": [(SIG, "#pragma opt_common_subs off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma opt_common_subs reset\n")],
    "p_lifetimes_off": [(SIG, "#pragma opt_lifetimes off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma opt_lifetimes reset\n")],
    "p_strength_off": [(SIG, "#pragma opt_strength_reduction off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma opt_strength_reduction reset\n")],
    "p_loop_off": [(SIG, "#pragma opt_loop_invariants off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma opt_loop_invariants reset\n")],
    "p_dead_off": [(SIG, "#pragma opt_dead_code off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma opt_dead_code reset\n")],
    "p_sched_off": [(SIG, "#pragma scheduling off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma scheduling reset\n")],
    "p_peep_off": [(SIG, "#pragma peephole off\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma peephole reset\n")],
    "p_ol2": [(SIG, "#pragma optimization_level 2\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma optimization_level reset\n")],
    "p_ol3": [(SIG, "#pragma optimization_level 3\n" + SIG), ("    return 0;\n}\n", "    return 0;\n}\n#pragma optimization_level reset\n")],
})

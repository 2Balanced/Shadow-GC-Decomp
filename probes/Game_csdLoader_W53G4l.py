"""Wave 53 (agent G4): G4k's best (tmp spelling of EvaluateCast): the pattern result as an inline's local."""
exec(open("probes/Game_csdLoader_W53G4k.py", encoding="utf-8").read().split("REPL = {\"base\": []}\nfor a")[0])
BASEV = fix(AA, VC["tmp"])
MF = "inline CValueR MakeFloatValue(float f) {\n    CValueR r;\n    r.m_float = f;\n    return r;\n}\n\n"
MF2 = "inline CValueR MakeFloatValue(float f) {\n    CValueR r;\n    *(float *)&r = f;\n    return r;\n}\n\n"
REPL = {"base": []}
for mn, mf in (("m1", MF), ("m2", MF2)):
    REPL[mn] = BASEV + [("CValueR EvaluateTrack(", mf + "CValueR EvaluateTrack("),
                        (R6, "        return MakeFloatValue(MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t));\n    }")]
REPL["blk"] = fix(BASEV, [(R6, "        {\n            CValueR r;\n            r.m_float = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n            return r;\n        }\n    }")])
CT = ("struct CValueR {\n    CValueR() {}\n", "struct CValueR {\n    CValueR() {}\n    CValueR(float f) { m_float = f; }\n")
REPL["ctor"] = BASEV + [(R6, "        return CValueR(MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t));\n    }")]
REPL["ctor"] = [(o, n.replace(*CT)) for o, n in REPL["ctor"]]
REPL["ctor2"] = [(o, n.replace(*CT)) for o, n in BASEV] + [(R6, "        CValueR r(MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t));\n        return r;\n    }")]
REPL["ctor3"] = [(o, n.replace(*CT)) for o, n in BASEV] + [(R6, "        float f = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return CValueR(f);\n    }")]
REPL["ctor4"] = [(o, n.replace(*CT)) for o, n in BASEV] + [(R6, "        t = MakePatternFrame((s32)k0->m_value.m_float, (s32)k1->m_value.m_float, t);\n        return CValueR(t);\n    }")]

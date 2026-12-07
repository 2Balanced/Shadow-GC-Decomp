"""Wave 56 (R3): fn_80476510 (Rt2dPathLock): where the expansions number their values."""
SCORE = ["fn_80476510"]
R1 = "    Rt2dPath *result = path;\n\n    if (path != 0 && path->numSegment != -1) {"
REPL = {}
REPL["noresult"] = [(R1, "    if (path != 0 && path->numSegment != -1) {"),
                    ("        } else {\n            result = 0;\n        }\n    }\n    return result;\n}",
                     "        } else {\n            return 0;\n        }\n    }\n    return path;\n}")]
REPL["count_first"] = [(R1, "    s32 count;\n    Rt2dPath *result = path;\n\n    if (path != 0 && path->numSegment != -1) {"),
                       ("        RwSList *list;\n        s32 count;\n", "        RwSList *list;\n")]

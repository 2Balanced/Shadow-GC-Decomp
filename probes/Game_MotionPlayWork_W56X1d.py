"""Wave 56 (X1): fn_804175C8: the root-move resolution (do-while) and/or the clearing loop as
expanded inline functions with their own counters."""
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
ANCH = "/* Applies the layers of a play work to their matrices and moves the root. */"
d0 = SRC.index("        do {\n", a)
d1 = SRC.index("        } while (again);\n", a) + len("        } while (again);\n")
DO = SRC[d0:d1]
c0 = SRC.index("        for (i = 0; i < work->m_layerCount; i++) {\n            index = work->m_order[i];\n            if (index == -1) {\n                break;\n            }\n            s_done[index] = 0;", a)
c1 = SRC.index("\n        }\n", c0) + len("\n        }\n")
CLR = SRC[c0:c1]
def dedent(t, n):
    return "\n".join(l[n:] if l.startswith(" " * n) else l for l in t.split("\n"))
DO_BODY = dedent(DO, 4).replace("layer = LayerAt(work, index);", "layer = &work->m_layers[index];")
DO_DECL = "    int i;\n    int again;\n    int index;\n    int j;\n    int parent;\n    MotionLayer *layer;\n    MotionWeightScale *scale;\n    float weight;\n    Vec3f *dst;\n    Vec3f *src;\n"
DO_INL = "inline void ResolveRootMoves(MotionPlayWork *work, Vec3f &root) {\n" + DO_DECL + DO_BODY + "}\n"
CLR_INL = "inline void ClearRootFlags(MotionPlayWork *work) {\n    int i;\n    int index;\n\n" + dedent(CLR, 4) + "}\n"
REPL = {"base": []}
REPL["do"] = [(DO, "        ResolveRootMoves(work, root);\n"), (ANCH, DO_INL + ANCH)]
REPL["clr"] = [(CLR, "        ClearRootFlags(work);\n"), (ANCH, CLR_INL + ANCH)]
REPL["do_clr"] = [(DO, "        ResolveRootMoves(work, root);\n"), (CLR, "        ClearRootFlags(work);\n"), (ANCH, CLR_INL + DO_INL + ANCH)]
e = SRC.index("\n}\n", a) + 3
FN = SRC[a:e]
def fnrep(*pairs):
    f = FN
    for o, n in pairs:
        assert o in f, o[:60]
        f = f.replace(o, n, 1)
    return f
REPL = {"base": []}
REPL["clr"] = [(FN, fnrep((CLR, "        ClearRootFlags(work);\n"))), (ANCH, CLR_INL + ANCH)]

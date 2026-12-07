"""Wave 56 (X1): fn_804175C8: colsim (relabel search) wants the do loop's second-loop counter (v57)
numbered above the CSE temporaries (an expanded inline's local) and index*4 (v70) below &s_done (v68)."""
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
b = SRC.index("        } while (again);", a)
s = SRC.index("            for (i = 0; i < work->m_layerCount; i++) {\n                index = work->m_order[i];\n                if (index == -1) {\n                    break;\n                }\n                if (s_done[index] != 0) {", a)
LOOP = SRC[s:b]
ANCH = "/* Applies the layers of a play work to their matrices and moves the root. */"
def body(decls, loop):
    return "inline void BlendRootMoves(MotionPlayWork *work) {\n" + decls + loop.replace("            ", "    ", 1).replace("\n        ", "\n") + "}\n"
REPL = {"base": []}
loop2 = LOOP.replace("layer = LayerAt(work, index);", "layer = &work->m_layers[index];")
D1 = "    int i;\n    int index;\n    int parent;\n    MotionLayer *layer;\n    MotionWeightScale *scale;\n    float weight;\n    Vec3f *dst;\n    Vec3f *src;\n    Vec3f root;\n"
REPL["inl_all"] = [(LOOP, "            BlendRootMoves(work);\n"), (ANCH, body(D1, loop2) + ANCH)]
D2 = "    Vec3f root;\n    Vec3f *src;\n    Vec3f *dst;\n    float weight;\n    MotionWeightScale *scale;\n    MotionLayer *layer;\n    int parent;\n    int index;\n    int i;\n"
REPL["inl_rev"] = [(LOOP, "            BlendRootMoves(work);\n"), (ANCH, body(D2, loop2) + ANCH)]
REPL.pop("inl_all"); REPL.pop("inl_rev")
def body2(decls, loop, sig="MotionPlayWork *work, Vec3f &root"):
    return "inline void BlendRootMoves(" + sig + ") {\n" + decls + loop.replace("            ", "    ", 1).replace("\n        ", "\n") + "}\n"
D1 = "    int i;\n    int index;\n    int parent;\n    MotionLayer *layer;\n    MotionWeightScale *scale;\n    float weight;\n    Vec3f *dst;\n    Vec3f *src;\n"
D2 = "    Vec3f *src;\n    Vec3f *dst;\n    float weight;\n    MotionWeightScale *scale;\n    MotionLayer *layer;\n    int parent;\n    int index;\n    int i;\n"
for nm, D in (("ref1", D1), ("ref2", D2)):
    REPL[nm] = [(LOOP, "            BlendRootMoves(work, root);\n"), (ANCH, body2(D, loop2) + ANCH)]

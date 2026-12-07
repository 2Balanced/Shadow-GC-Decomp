"""Wave 56 (X1): fn_804175C8, colsim relabel zeros: s_done loop counter above the CSE temporaries
(an expanded inline's local), its index a caller local declared beside j, the last loop's layer an
inline result, the first loop's offset a declared local."""
import itertools
SCORE = ["fn_804175C8"]
SRC = open("src/Game/MotionPlayWork.cpp", encoding="utf-8").read()
a = SRC.index('extern "C" void fn_804175C8(MotionPlayWork *work) {')
b = SRC.index("        } while (again);", a)
s = SRC.index("            for (i = 0; i < work->m_layerCount; i++) {\n                index = work->m_order[i];\n                if (index == -1) {\n                    break;\n                }\n                if (s_done[index] != 0) {", a)
LOOP = SRC[s:b]
ANCH = "/* Applies the layers of a play work to their matrices and moves the root. */"
loop2 = LOOP.replace("layer = LayerAt(work, index);", "layer = &work->m_layers[index];")
def inl(decls, loop, sig):
    return "inline void BlendRootMoves(" + sig + ") {\n" + decls + loop.replace("            ", "    ", 1).replace("\n        ", "\n") + "}\n"
D1 = "    int i;\n    int parent;\n    MotionLayer *layer;\n    MotionWeightScale *scale;\n    float weight;\n    Vec3f *dst;\n    Vec3f *src;\n"
FINAL_OLD = "            layer = &work->m_layers[idx];\n            if (!(layer->m_flags & 4)) {"
FINAL_NEW = "            layer = LayerAt(work, idx);\n            if (!(layer->m_flags & 4)) {"
assert SRC.index(FINAL_OLD, a) > a
FIRST = """    for (i = 0; i < work->m_layerCount; i++) {
        index = work->m_order[i];
        if (index == -1) {
            break;
        }
        layer = &work->m_layers[index];
        if (i != 0 && !(layer->m_flags & 4)) {"""
assert SRC.index(FIRST, a) > a
FIRST_OFF = FIRST.replace("for (i = 0; i < work->m_layerCount; i++) {\n        index = work->m_order[i];",
    "for (i = 0, off = 0; i < work->m_layerCount; i++, off += 4) {\n        index = *(int *)((u8 *)work->m_order + off);")
DECL_HEAD = "    int n;\n    int idx;\n    int j;\n    int index;\n"
DECL_LAST = "    Vec3f position;\n"
assert SRC.index(DECL_LAST, a) > a
heads = {
    "ixA": "    int n;\n    int idx;\n    int ix;\n    int j;\n    int index;\n",
    "ixB": "    int n;\n    int idx;\n    int j;\n    int ix;\n    int index;\n",
    "ixC": "    int n;\n    int idx;\n    int j;\n    int index;\n    int ix;\n",
    "ixD": "    int ix;\n    int n;\n    int idx;\n    int j;\n    int index;\n",
}
REPL = {"base": []}
for hk, head in heads.items():
    for fin in (0, 1):
        for off in (0, 1):
            r = [(LOOP, "            BlendRootMoves(work, ix, root);\n"),
                 (ANCH, inl(D1, loop2, "MotionPlayWork *work, int &index, Vec3f &root") + ANCH),
                 (DECL_HEAD, head)]
            if fin:
                r.append((FINAL_OLD, FINAL_NEW))
            if off:
                r.append((FIRST, FIRST_OFF))
                r.append((DECL_LAST, DECL_LAST + "    int off;\n"))
            REPL["%s_f%d_o%d" % (hk, fin, off)] = r

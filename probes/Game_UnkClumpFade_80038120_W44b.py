"""Wave 44: fn_80038D24 through FindNodeFrame (the callback stays written out), the search id read
into a local AHEAD of the loop, and every declaration order of the locals: in an expansion GC/2.7
gives the later-declared local the lower register (measured in _W44), and retail has id r4, node
frame r5, offset r6, entry r7."""
import itertools
SCORE = ["fn_80038D24"]
SRC = open("src/Game/UnkClumpFade_80038120.cpp", encoding="utf-8").read()
a = SRC.index("inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {")
b = SRC.index("/* Matches since wave 43 written out rather than through FindNodeFrame")
INL = SRC[a:b]
DECL = {"i": "    int i;\n", "n": "    RwFrame *nodeFrame;\n", "e": "    RpHAnimNodeInfo *info;\n", "d": "    s32 id;\n"}
def fn(order, loop):
    return """inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {
%s    if (search->m_frame != 0) {
        return frame;
    }
    RpHAnimHierarchy *hierarchy = fn_8044757C(frame);
    if (hierarchy != 0) {
%s    }
    fn_8048752C(frame, (RwFrameCallBack)fn_80038DD8, search);
    return frame;
}

""" % ("".join(DECL[k] for k in order), loop)
BODY_E = """            info = &hierarchy->pNodeInfo[i];
            nodeFrame = info->pFrame;
            if (nodeFrame != 0 && id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
BODY_T = BODY_E.replace("            info = &hierarchy->pNodeInfo[i];\n", "").replace("info->", "hierarchy->pNodeInfo[i].")
HEADS = {
  "a": "        id = search->m_id;\n        for (i = 0; i < hierarchy->numNodes; i++) {\n",
  "b": "        i = 0;\n        id = search->m_id;\n        for (; i < hierarchy->numNodes; i++) {\n",
  "c": "        for (i = 0, id = search->m_id; i < hierarchy->numNodes; i++) {\n",
}
REPL = {}
for h, head in HEADS.items():
    for order in itertools.permutations("ined"):
        REPL["e%s_%s" % (h, "".join(order))] = [(INL, fn(order, head + BODY_E))]
    for order in itertools.permutations("ind"):
        REPL["t%s_%s" % (h, "".join(order))] = [(INL, fn(order, head + BODY_T))]

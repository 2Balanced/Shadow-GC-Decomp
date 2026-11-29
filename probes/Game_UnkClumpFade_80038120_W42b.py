"""Wave 42: FindNodeFrame (fn_80038DD8, fn_80038D24; retail: offset r4, id r5) with copy
propagation off and its locals declared at the top in every order, with and without the id in a
local of its own."""
import itertools
SCORE = ["fn_80038DD8", "fn_80038D24"]
OLD = """inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {
    if (search->m_frame != 0) {
        return frame;
    }
    RpHAnimHierarchy *hierarchy = fn_8044757C(frame);
    if (hierarchy != 0) {
        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
    }
    fn_8048752C(frame, (RwFrameCallBack)fn_80038DD8, search);
    return frame;
}
"""
D = {"h": "    RpHAnimHierarchy *hierarchy;\n", "n": "    RwFrame *nodeFrame;\n", "i": "    int i;\n", "c": "    int count;\n"}
def mk(order, count):
    lim = "count" if count else "hierarchy->numNodes"
    return ("#pragma opt_propagation off\ninline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {\n" + "".join(D[c] for c in order) + """    if (search->m_frame != 0) {
        return frame;
    }
    hierarchy = fn_8044757C(frame);
    if (hierarchy != 0) {
""" + ("        count = hierarchy->numNodes;\n" if count else "") + """        for (i = 0; i < """ + lim + """; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
    }
    fn_8048752C(frame, (RwFrameCallBack)fn_80038DD8, search);
    return frame;
}
#pragma opt_propagation reset
""")
REPL = {}
for p in itertools.permutations("hni"):
    o = "".join(p)
    REPL["p_" + o] = [(OLD, mk(o, False))]
for p in itertools.permutations("hnic"):
    o = "".join(p)
    REPL["pc_" + o] = [(OLD, mk(o, True))]

"""Wave 43: FindNodeFrame's loop (retail: offset r4, search id r5)."""
SCORE = ["fn_80038DD8", "fn_80038D24"]
L = """        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
def v(body):
    return [(L, body)]
REPL = {
    "base": [],
    "info_ptr": v("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];
            RwFrame *nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""),
    "nf_inner": v("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RwFrame *nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""),
    "nested_if": v("""        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0) {
                if (search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                    search->m_frame = nodeFrame;
                    return frame;
                }
            }
        }
"""),
    "while_loop": v("""        RwFrame *nodeFrame;
        int i = 0;
        while (i < hierarchy->numNodes) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
            i++;
        }
"""),
    "break_out": v("""        RwFrame *nodeFrame;
        int i;
        for (i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                break;
            }
        }
        if (i < hierarchy->numNodes) {
            search->m_frame = nodeFrame;
            return frame;
        }
"""),
    "info_ref": v("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo &info = hierarchy->pNodeInfo[i];
            if (info.pFrame != 0 && search->m_id == info.nodeID) {
                search->m_frame = info.pFrame;
                return frame;
            }
        }
"""),
}

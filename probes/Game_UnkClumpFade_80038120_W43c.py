"""Wave 43: fn_80038DD8 written out instead of calling the inline FindNodeFrame (a scratch copy
written out gets retail's offset r4 / id r5)."""
SCORE = ["fn_80038DD8", "fn_80038D24"]
DD8 = """extern "C" RwFrame *fn_80038DD8(RwFrame *frame, UnkNodeSearch_80038D24 *search) {
    return FindNodeFrame(frame, search);
}
"""
DD8_OUT = """extern "C" RwFrame *fn_80038DD8(RwFrame *frame, UnkNodeSearch_80038D24 *search) {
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
REPL = {
    "base": [],
    "dd8_out": [(DD8, DD8_OUT)],
}
LOOPV = """        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
def dd8(loop, head=""):
    return [(DD8, DD8_OUT.replace(LOOPV, loop).replace("    if (search->m_frame != 0) {\n        return frame;\n    }\n", head + "    if (search->m_frame != 0) {\n        return frame;\n    }\n", 1))]
REPL["o_inner"] = dd8("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RwFrame *nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["o_info"] = dd8("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];
            RwFrame *nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["o_info2"] = dd8("""        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];
            nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["o_top"] = dd8(LOOPV.replace("        RwFrame *nodeFrame;\n", ""), "    RwFrame *nodeFrame;\n")
REPL["o_i_top"] = dd8(LOOPV.replace("        for (int i = 0;", "        for (i = 0;"), "    int i;\n")
REPL["o_i_first"] = dd8(LOOPV.replace("        RwFrame *nodeFrame;\n        for (int i = 0;", "        int i;\n        RwFrame *nodeFrame;\n        for (i = 0;"))
REPL["o_info_ref"] = dd8("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo &info = hierarchy->pNodeInfo[i];
            if (info.pFrame != 0 && search->m_id == info.nodeID) {
                search->m_frame = info.pFrame;
                return frame;
            }
        }
""")
INFO2 = """        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];
            nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
INFOREF = """        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo &info = hierarchy->pNodeInfo[i];
            if (info.pFrame != 0 && search->m_id == info.nodeID) {
                search->m_frame = info.pFrame;
                return frame;
            }
        }
"""
REPL["inl_info2"] = [(LOOPV, INFO2)]
REPL["inl_inforef"] = [(LOOPV, INFOREF)]
REPL["inl_info2_dd8out"] = [(LOOPV, INFO2)] + dd8(INFO2)
REPL["inl_inforef_dd8out"] = [(LOOPV, INFOREF)] + dd8(INFOREF)
DD8FIX = dd8(INFO2)
def inl(loop):
    return [(LOOPV, loop)] + DD8FIX
REPL["d24_id_local"] = inl("""        RwFrame *nodeFrame;
        s32 id = search->m_id;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["d24_id_local_first"] = inl("""        s32 id = search->m_id;
        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["d24_inner"] = inl("""        for (int i = 0; i < hierarchy->numNodes; i++) {
            RwFrame *nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["d24_i_first"] = inl("""        int i;
        RwFrame *nodeFrame;
        for (i = 0; i < hierarchy->numNodes; i++) {
            nodeFrame = hierarchy->pNodeInfo[i].pFrame;
            if (nodeFrame != 0 && search->m_id == hierarchy->pNodeInfo[i].nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
""")
REPL["d24_swapcmp"] = inl(LOOPV.replace("search->m_id == hierarchy->pNodeInfo[i].nodeID", "hierarchy->pNodeInfo[i].nodeID == search->m_id"))
REPL["d24_cur"] = DD8FIX
D24 = """extern "C" RwFrame *fn_80038D24(RpClump *clump, s32 id) {
    UnkNodeSearch_80038D24 search;
    RwFrame *root = fn_804872D8(clump->frame);
    search.m_id = id;
    search.m_frame = 0;
    FindNodeFrame(root, &search);
    return search.m_frame;
}
"""
def d24(body):
    return [(D24, body)] + DD8FIX
OUTBODY = """    if (search.m_frame == 0) {
        RpHAnimHierarchy *hierarchy = fn_8044757C(root);
        if (hierarchy != 0) {
            RwFrame *nodeFrame;
            for (int i = 0; i < hierarchy->numNodes; i++) {
                nodeFrame = hierarchy->pNodeInfo[i].pFrame;
                if (nodeFrame != 0 && search.m_id == hierarchy->pNodeInfo[i].nodeID) {
                    search.m_frame = nodeFrame;
                    goto done;
                }
            }
        }
        fn_8048752C(root, (RwFrameCallBack)fn_80038DD8, &search);
    }
done:
"""
REPL["d24_out"] = d24(D24.replace("    FindNodeFrame(root, &search);\n", OUTBODY))
REPL["d24_out_id"] = d24(D24.replace("    FindNodeFrame(root, &search);\n", OUTBODY.replace("            RwFrame *nodeFrame;\n", "            s32 sid = search.m_id;\n            RwFrame *nodeFrame;\n").replace("search.m_id == hierarchy", "sid == hierarchy")))
REPL["d24_out_id2"] = d24(D24.replace("    FindNodeFrame(root, &search);\n", OUTBODY.replace("            RwFrame *nodeFrame;\n", "            RwFrame *nodeFrame;\n            s32 sid = search.m_id;\n").replace("search.m_id == hierarchy", "sid == hierarchy")))
REPL["d24_out_info"] = d24(D24.replace("    FindNodeFrame(root, &search);\n", OUTBODY.replace("                nodeFrame = hierarchy->pNodeInfo[i].pFrame;\n                if (nodeFrame != 0 && search.m_id == hierarchy->pNodeInfo[i].nodeID) {\n", "                RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];\n                nodeFrame = info->pFrame;\n                if (nodeFrame != 0 && search.m_id == info->nodeID) {\n")))

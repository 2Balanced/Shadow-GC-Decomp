"""Wave 44: fn_80038D24 and fn_80038DD8 from ONE body (the callback itself inline, expanded in
fn_80038D24), scored on both: retail's standalone copy has offset r4, id r5, node frame r6 and
its expansion id r4, node frame r5, offset r6."""
SCORE = ["fn_80038D24", "fn_80038DD8"]
SRC = open("src/Game/UnkClumpFade_80038120.cpp", encoding="utf-8").read()
a = SRC.index("inline RwFrame *FindNodeFrame(RwFrame *frame, UnkNodeSearch_80038D24 *search) {")
b = SRC.index("/* Matches since wave 43 written out rather than through FindNodeFrame")
INL = SRC[a:b]
c = SRC.index("extern \"C\" RwFrame *fn_80038DD8(RwFrame *frame, UnkNodeSearch_80038D24 *search) {")
d = SRC.index("/* The frame of node id of clump's hierarchy.")
CB = SRC[c:d]
CALL = "    FindNodeFrame(root, &search);\n"
def body(loop, sig="RwFrame *frame, UnkNodeSearch_80038D24 *search", pre=""):
    return """extern "C" inline RwFrame *fn_80038DD8(%s) {
%s    if (search->m_frame != 0) {
        return frame;
    }
    RpHAnimHierarchy *hierarchy = fn_8044757C(frame);
    if (hierarchy != 0) {
%s    }
    fn_8048752C(frame, (RwFrameCallBack)fn_80038DD8, search);
    return frame;
}

""" % (sig, pre, loop)
L_ENTRY = """        RwFrame *nodeFrame;
        for (int i = 0; i < hierarchy->numNodes; i++) {
            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];
            nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
L_TWICE = L_ENTRY.replace("            RpHAnimNodeInfo *info = &hierarchy->pNodeInfo[i];\n", "").replace("info->", "hierarchy->pNodeInfo[i].")
def V(loop, **kw):
    return [(INL, ""), (CB, body(loop, **kw)), (CALL, "    fn_80038DD8(root, &search);\n")]
REPL = {
  "entry": V(L_ENTRY),
  "twice": V(L_TWICE),
  "entry_in": V(L_ENTRY.replace("        RwFrame *nodeFrame;\n", "").replace("            nodeFrame = info->pFrame;", "            RwFrame *nodeFrame = info->pFrame;")),
  "twice_in": V(L_TWICE.replace("        RwFrame *nodeFrame;\n", "").replace("            nodeFrame = hier", "            RwFrame *nodeFrame = hier")),
  "entry_rev": V(L_ENTRY.replace("search->m_id == info->nodeID", "info->nodeID == search->m_id")),
  "twice_rev": V(L_TWICE.replace("search->m_id == hierarchy->pNodeInfo[i].nodeID", "hierarchy->pNodeInfo[i].nodeID == search->m_id")),
  "entry_i_out": V(L_ENTRY.replace("        RwFrame *nodeFrame;\n        for (int i = 0;", "        RwFrame *nodeFrame;\n        int i;\n        for (i = 0;")),
  "entry_i_first": V(L_ENTRY.replace("        RwFrame *nodeFrame;\n        for (int i = 0;", "        int i;\n        RwFrame *nodeFrame;\n        for (i = 0;")),
  "entry_void": V(L_ENTRY, sig="RwFrame *frame, void *data", pre="    UnkNodeSearch_80038D24 *search = (UnkNodeSearch_80038D24 *)data;\n"),
  "twice_void": V(L_TWICE, sig="RwFrame *frame, void *data", pre="    UnkNodeSearch_80038D24 *search = (UnkNodeSearch_80038D24 *)data;\n"),
  "entry_nested": V(L_ENTRY.replace("if (nodeFrame != 0 && search->m_id == info->nodeID) {\n                search->m_frame = nodeFrame;\n                return frame;\n            }", "if (nodeFrame != 0) {\n                if (search->m_id == info->nodeID) {\n                    search->m_frame = nodeFrame;\n                    return frame;\n                }\n            }")),
  "entry_noframe": V(L_ENTRY.replace("        RwFrame *nodeFrame;\n", "").replace("            nodeFrame = info->pFrame;\n", "").replace("nodeFrame != 0", "info->pFrame != 0").replace("search->m_frame = nodeFrame", "search->m_frame = info->pFrame")),
  "entry_ptrloop": V("""        RpHAnimNodeInfo *info = hierarchy->pNodeInfo;
        for (int i = 0; i < hierarchy->numNodes; i++, info++) {
            RwFrame *nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""),
}

# every order of the four locals declared at the top of the function
import itertools
DECL = {"h": "    RpHAnimHierarchy *hierarchy;\n", "i": "    int i;\n", "n": "    RwFrame *nodeFrame;\n", "e": "    RpHAnimNodeInfo *info;\n"}
def top(order, loop):
    return """extern "C" inline RwFrame *fn_80038DD8(RwFrame *frame, UnkNodeSearch_80038D24 *search) {
%s    if (search->m_frame != 0) {
        return frame;
    }
    hierarchy = fn_8044757C(frame);
    if (hierarchy != 0) {
%s    }
    fn_8048752C(frame, (RwFrameCallBack)fn_80038DD8, search);
    return frame;
}

""" % ("".join(DECL[k] for k in order), loop)
LT = """        for (i = 0; i < hierarchy->numNodes; i++) {
            info = &hierarchy->pNodeInfo[i];
            nodeFrame = info->pFrame;
            if (nodeFrame != 0 && search->m_id == info->nodeID) {
                search->m_frame = nodeFrame;
                return frame;
            }
        }
"""
for order in itertools.permutations("hine"):
    REPL["top_" + "".join(order)] = [(INL, ""), (CB, top(order, LT)), (CALL, "    fn_80038DD8(root, &search);\n")]

# the id in a local assigned inside the loop (standalone: loaded every pass; expanded: hoisted)
DECL["d"] = "    s32 id;\n"
LD1 = LT.replace("            nodeFrame = info->pFrame;\n            if (nodeFrame != 0 && search->m_id == info->nodeID) {", "            nodeFrame = info->pFrame;\n            id = search->m_id;\n            if (nodeFrame != 0 && id == info->nodeID) {")
LD2 = LT.replace("            if (nodeFrame != 0 && search->m_id == info->nodeID) {", "            if (nodeFrame != 0 && (id = search->m_id) == info->nodeID) {")
for order in itertools.permutations("ined"):
    REPL["d1_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LD1)), (CALL, "    fn_80038DD8(root, &search);\n")]
    REPL["d2_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LD2)), (CALL, "    fn_80038DD8(root, &search);\n")]

# id local set ahead of the node frame; and the entry indexed twice with the id local
LD3 = LT.replace("            nodeFrame = info->pFrame;\n", "            id = search->m_id;\n            nodeFrame = info->pFrame;\n").replace("search->m_id == info->nodeID", "id == info->nodeID")
LD4 = LD1.replace("            info = &hierarchy->pNodeInfo[i];\n", "").replace("info->", "hierarchy->pNodeInfo[i].")
LD5 = LD3.replace("            info = &hierarchy->pNodeInfo[i];\n", "").replace("info->", "hierarchy->pNodeInfo[i].")
LT2 = LT.replace("            info = &hierarchy->pNodeInfo[i];\n", "").replace("info->", "hierarchy->pNodeInfo[i].")
for order in itertools.permutations("ined"):
    REPL["d3_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LD3)), (CALL, "    fn_80038DD8(root, &search);\n")]
for order in itertools.permutations("ind"):
    REPL["d4_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LD4)), (CALL, "    fn_80038DD8(root, &search);\n")]
    REPL["d5_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LD5)), (CALL, "    fn_80038DD8(root, &search);\n")]
for order in itertools.permutations("in"):
    REPL["t2_" + "".join(order)] = [(INL, ""), (CB, top("h" + "".join(order), LT2)), (CALL, "    fn_80038DD8(root, &search);\n")]

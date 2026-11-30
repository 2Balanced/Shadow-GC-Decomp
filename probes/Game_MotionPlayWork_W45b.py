"""Wave 45 (t1): fn_8041A83C: retail colours model, work (params first: 19+ neighbours) and then
scaled, channel, root; the locals declared in that order."""
D = """    int root = 0;
    MotionCallback *channel = model->m_callbacks;
    int scaled = 0;
    MotionBody *header = model->m_header;
"""
ALTS = {
    "decl": (D, ["""    int scaled = 0;
    MotionCallback *channel = model->m_callbacks;
    int root = 0;
    MotionBody *header = model->m_header;
""", """    int scaled;
    MotionCallback *channel;
    int root;
    MotionBody *header;
    root = 0;
    channel = model->m_callbacks;
    scaled = 0;
    header = model->m_header;
""", """    int scaled;
    MotionCallback *channel;
    int root;
    MotionBody *header;
    scaled = 0;
    channel = model->m_callbacks;
    root = 0;
    header = model->m_header;
""", """    MotionBody *header;
    int scaled;
    MotionCallback *channel;
    int root;
    root = 0;
    channel = model->m_callbacks;
    scaled = 0;
    header = model->m_header;
"""]),
}
R = """    if (scaled) {
        for (i = 0; i < work->m_layerCount; i++) {
            index = work->m_order[i];
            if (index == -1) {
                break;
            }
            lbl_805E14F0[index] = saved[index];
        }
    }
    if (model->m_next) {
        fn_8041A83C(work, model->m_next);
    }
"""
ALTS["restore"] = (R, [R.replace("i < work->m_layerCount; i++) {\n            index", "i < LayerCount(work); i++) {\n            index"),
                       R.replace("    if (model->m_next) {\n        fn_8041A83C(work, model->m_next);", "    if (NextFrame(model)) {\n        fn_8041A83C(work, NextFrame(model));"),
                       R.replace("i < work->m_layerCount; i++) {\n            index", "i < LayerCount(work); i++) {\n            index").replace("    if (model->m_next) {\n        fn_8041A83C(work, model->m_next);", "    if (NextFrame(model)) {\n        fn_8041A83C(work, NextFrame(model));"),
                       ])
ALTS["child"] = ("    if (model->m_child) {\n        fn_8041A83C(work, model->m_child);\n", ["    if (ChildFrame(model)) {\n        fn_8041A83C(work, ChildFrame(model));\n"])
H = "/* Walks a model frame and its children and siblings, running their channels and storing their\n"
ALTS["helpers"] = (H, ["inline MotionModel *NextFrame(MotionModel *m) {\n    return m->m_next;\n}\ninline MotionModel *ChildFrame(MotionModel *m) {\n    return m->m_child;\n}\ninline int LayerCount(MotionPlayWork *work);\n" + H])
ALTS_MODE = "cross"

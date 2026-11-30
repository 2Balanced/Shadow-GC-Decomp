"""Wave 43, RenderWare/RpPTankGameCubeRender: fn_80448D04 declaration orders."""
SCORE = ["fn_80448D04"]
TOP = """void *fn_80448D04(void *object, R2GxNodeData *node) {
    static const GXColor white = {255, 255, 255, 255};
    static const GXColor black = {0, 0, 0, 255};
    R2Atomic *atomic = object;
    R2PTank *tank = PTANK_OF(atomic);
    u32 platFlags = tank->submitMask;
    R2VertexDesc *desc = VERTEX_DESC(atomic->geometry);
    u8 enable;
    s32 ambSrc;
    s32 matSrc;
    GXColor color;
"""
ST = """void *fn_80448D04(%s) {
    static const GXColor white = {255, 255, 255, 255};
    static const GXColor black = {0, 0, 0, 255};
%s"""
V = {
 "p1": ("R2Atomic *atomic, R2GxNodeData *node", """    R2PTank *tank = PTANK_OF(atomic);
    u32 platFlags = tank->submitMask;
    u8 enable;
    R2VertexDesc *desc = VERTEX_DESC(atomic->geometry);
    s32 ambSrc;
    s32 matSrc;
    GXColor color;
"""),
 "p2": ("R2Atomic *atomic, R2GxNodeData *node", """    R2PTank *tank = PTANK_OF(atomic);
    u32 platFlags = tank->submitMask;
    R2VertexDesc *desc = VERTEX_DESC(atomic->geometry);
    u8 enable;
    s32 ambSrc;
    s32 matSrc;
    GXColor color;
"""),
 "p3": ("R2Atomic *atomic, R2GxNodeData *node", """    R2PTank *tank;
    u32 platFlags;
    u8 enable;
    s32 ambSrc;
    s32 matSrc;
    R2VertexDesc *desc;
    GXColor color;

    tank = PTANK_OF(atomic);
    platFlags = tank->submitMask;
    desc = VERTEX_DESC(atomic->geometry);
"""),
 "o1": ("void *object, R2GxNodeData *node", """    R2PTank *tank = PTANK_OF(object);
    u32 platFlags = tank->submitMask;
    R2VertexDesc *desc = VERTEX_DESC(((R2Atomic *)object)->geometry);
    u8 enable;
    s32 ambSrc;
    s32 matSrc;
    GXColor color;
    R2Atomic *atomic = object;
"""),
}
REPL = {k: [(TOP, ST % v)] for k, v in V.items()}

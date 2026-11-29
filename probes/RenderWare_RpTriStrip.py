r'''RenderWare/RpTriStrip.c (wave 42): fn_8045CA38, the build-mesh triangle comparator: retail's index
fields take r27-r31 in another order.'''
OLD = r'''    left_value |= (*(u16 *)((u8 *)*left_argument + 16) > *(u16 *)((u8 *)*right_argument + 16)) ? 8 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 16) < *(u16 *)((u8 *)*right_argument + 16)) ? 8 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 18) > *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 18) < *(u16 *)((u8 *)*right_argument + 18)) ? 4 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 14) > *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 14) < *(u16 *)((u8 *)*right_argument + 14)) ? 2 : 0;
    left_value |= (*(u16 *)((u8 *)*left_argument + 12) > *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
    right_value |= (*(u16 *)((u8 *)*left_argument + 12) < *(u16 *)((u8 *)*right_argument + 12)) ? 1 : 0;
'''
T = r'''    {
        const RpBuildMeshTriangle *t1 = *(const RpBuildMeshTriangle **)left_argument;
        const RpBuildMeshTriangle *t2 = *(const RpBuildMeshTriangle **)right_argument;
%s    }
'''
LINES = {
    "r": ("rasterIndex", 8), "p": ("pipelineIndex", 4), "t": ("textureIndex", 2), "m": ("matIndex", 1),
}
def body(order, split=False):
    s = ""
    if not split:
        for k in order:
            f, b = LINES[k]
            s += "        left_value |= (t1->%s > t2->%s) ? %d : 0;\n" % (f, f, b)
            s += "        right_value |= (t1->%s < t2->%s) ? %d : 0;\n" % (f, f, b)
    else:
        for k in order:
            f, b = LINES[k]
            s += "        left_value |= (t1->%s > t2->%s) ? %d : 0;\n" % (f, f, b)
        for k in order:
            f, b = LINES[k]
            s += "        right_value |= (t1->%s < t2->%s) ? %d : 0;\n" % (f, f, b)
    return T % s
REPL = {
    "typed": [(OLD, body("rptm"))],
    "typed_split": [(OLD, body("rptm", True))],
}
SCORE = ["fn_8045CA38"]

# Wave 42 probes for RenderWare/Rt2dPath fn_80475260 (Rt2dPathClose): float register numbering.
import itertools
SYMBOLS = {"fn_80475260": "Rt2dPath *fn_80475260(Rt2dPath *path) {"}
TAIL = """    {
        f32 sumX;
        f32 sumY;
        f32 scale;

        sumY = first->normal.y + last->normal.y;
        sumX = first->normal.x + last->normal.x;
        scale = 1.0f / (first->normal.x * sumX + first->normal.y * sumY);
        last->normal.x = sumX * scale;
        last->normal.y = sumY * scale;
    }
    first->normal = last->normal;
    sub->closed = 1;
    return path;
"""
HEAD = """    Rt2dPath *sub = path->curr;
    s32 count = fn_8047E03C(sub->segments);
    Rt2dPathNode *first = (Rt2dPathNode *)fn_8047DFAC(sub->segments);
    Rt2dPathNode *last = (Rt2dPathNode *)fn_8047E0CC(sub->segments, count - 1);
"""
RELOAD = """        first = (Rt2dPathNode *)fn_8047DFAC(sub->segments);
        last = (Rt2dPathNode *)fn_8047E0CC(sub->segments, count);
"""
B = {}
# 1: no outer difference variables
B["nodiff"] = HEAD + """    RwV2d start;

    start = first->pos;
    if (0.0f != start.y - last->pos.y || 0.0f != last->pos.x - start.x) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
B["nodiff2"] = HEAD + """    RwV2d start;

    start = first->pos;
    if (start.y - last->pos.y != 0.0f || last->pos.x - start.x != 0.0f) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
# 2: differences in a block of their own
B["block"] = HEAD + """    RwV2d start;
    RwBool open;

    start = first->pos;
    {
        f32 dy = start.y - last->pos.y;
        f32 dx = last->pos.x - start.x;

        open = 0.0f != dy || 0.0f != dx;
    }
    if (open) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
# 3: start initialised at its declaration, various positions
for order in itertools.permutations(["    RwV2d start = first->pos;\n", "    f32 dx;\n", "    f32 dy;\n"]):
    name = "init_" + "".join(o.strip()[4:6] for o in order)
    body = HEAD + "".join(order) + """
    dy = start.y - last->pos.y;
    dx = last->pos.x - start.x;
    if (0.0f != dy || 0.0f != dx) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
    B[name] = body
# 4: the call passes y read again from first
B["firstpos"] = HEAD + """    RwV2d start;
    f32 dx;
    f32 dy;

    start = first->pos;
    dy = start.y - last->pos.y;
    dx = last->pos.x - start.x;
    if (0.0f != dy || 0.0f != dx) {
        RwV2d pos = start;
        fn_80474EA0(path, pos.x, pos.y);
""" + RELOAD + "    }\n" + TAIL
# 5: x and y as float locals from start
B["xy"] = HEAD + """    RwV2d start;
    f32 dx;
    f32 dy;
    f32 y;

    start = first->pos;
    y = start.y;
    dy = y - last->pos.y;
    dx = last->pos.x - start.x;
    if (0.0f != dy || 0.0f != dx) {
        fn_80474EA0(path, start.x, y);
""" + RELOAD + "    }\n" + TAIL
# 6: the differences as a vector
B["vec"] = HEAD + """    RwV2d start;
    RwV2d d;

    start = first->pos;
    d.y = start.y - last->pos.y;
    d.x = last->pos.x - start.x;
    if (0.0f != d.y || 0.0f != d.x) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
B["vec2"] = HEAD + """    RwV2d start;
    RwV2d d;

    start = first->pos;
    d.x = start.y - last->pos.y;
    d.y = last->pos.x - start.x;
    if (0.0f != d.x || 0.0f != d.y) {
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
# 7: path->curr used directly (no sub local) except where retail keeps it
B["nosub_ifcurr"] = """    Rt2dPath *sub = path->curr;
    s32 count = fn_8047E03C(sub->segments);
    Rt2dPathNode *first = (Rt2dPathNode *)fn_8047DFAC(sub->segments);
    Rt2dPathNode *last = (Rt2dPathNode *)fn_8047E0CC(sub->segments, count - 1);
    RwV2d start;
    f32 dx;
    f32 dy;

    start = first->pos;
    dy = start.y - last->pos.y;
    dx = last->pos.x - start.x;
    if (0.0f != dy) {
        goto add;
    }
    if (0.0f != dx) {
add:
        fn_80474EA0(path, start.x, start.y);
""" + RELOAD + "    }\n" + TAIL
BODIES = {"fn_80475260": B}

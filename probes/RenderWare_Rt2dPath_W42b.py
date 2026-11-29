# Wave 42: Rt2dPathLineto as a wrapper around a static helper that the close also inlines;
# declaration orders of the helper's float locals.
import itertools
OLD_START = "/* Adds a line to (x, y) and gives the corner before it the bisecting normal. */\nRt2dPath *fn_80474EA0(Rt2dPath *path, f32 x, f32 y) {"
src = open("src/RenderWare/Rt2dPath.c", encoding="utf-8").read().replace("\r\n", "\n")
i = src.index(OLD_START)
j = src.index("/* Adds a line to `pos` to a sub-path", i)
OLD = src[i:j]
BODY_TMPL = """    s32 count = fn_8047E03C(path->curr->segments);
    Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(path->curr->segments, 0x30190);
%s
    node->type = 1;
    node->pos.x = x;
    node->pos.y = y;
    dy = y - node[-1].pos.y;
    dx = node[-1].pos.x - x;
    squared = dy * dy + dx * dx;
    length = fn_80482340(squared);
    inverse = fn_80482394(squared);
    node->normal.x = dy * inverse;
    node->normal.y = dx * inverse;
    node->dist = node[-1].dist + length;
    if (count > 1) {
        f32 sumX;
        f32 sumY;
        f32 scale;

        sumY = node[-1].normal.y + node->normal.y;
        sumX = node[-1].normal.x + node->normal.x;
        scale = 1.0f / (node[-1].normal.x * sumX + node[-1].normal.y * sumY);
        node[-1].normal.x = sumX * scale;
        node[-1].normal.y = sumY * scale;
    } else {
        node[-1].normal = node->normal;
    }
    return path;
"""
REPL = {}
names = ["length", "dy", "dx", "squared", "inverse"]
for perm in itertools.permutations(names):
    decl = "".join("    f32 %s;\n" % n for n in perm)
    body = BODY_TMPL % decl
    new = ("static Rt2dPath *PathLineto(Rt2dPath *path, f32 x, f32 y) {\n" + body + "}\n\n"
           "/* Adds a line to (x, y) and gives the corner before it the bisecting normal. */\n"
           "Rt2dPath *fn_80474EA0(Rt2dPath *path, f32 x, f32 y) {\n    return PathLineto(path, x, y);\n}\n\n")
    REPL["w_" + "_".join(p[:2] for p in perm)] = [(OLD, new), ("        fn_80474EA0(path, start.x, start.y);", "        PathLineto(path, start.x, start.y);")]
SCORE = ["fn_80474EA0", "fn_80475260"]

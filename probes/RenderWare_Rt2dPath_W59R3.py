"""Wave 59 (R3): fn_804754F4: one of the two line expansions written out in the function (its
locals then cost no @N numbers: an expansion of the line inline costs 15, retail's 0.5f is 15
below ours), each with every declaration order of the five float locals."""
import itertools
SCORE = ["fn_804754F4"]
FLATCALL = "            SubPathLinetoFlat(sub, &p[3]);\n"
STOPCALL = "        SubPathLineto(sub, &p[3]);\n"


def body(ind, order, cnt_first=True):
    i = ind
    head = [i + "s32 count = fn_8047E03C(sub->segments);\n",
            i + "Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(sub->segments, 0x30190);\n"]
    if not cnt_first:
        head = head[::-1]
        head = [i + "Rt2dPathNode *node;\n", i + "s32 count = fn_8047E03C(sub->segments);\n"]
    decl = "".join(i + "f32 %s;\n" % v for v in order)
    code = [
        "node->type = 1;", "node->pos.x = p[3].x;", "node->pos.y = p[3].y;",
        "dy = p[3].y - node[-1].pos.y;", "dx = node[-1].pos.x - p[3].x;",
        "squared = dy * dy + dx * dx;", "length = fn_80482340(squared);",
        "inverse = fn_80482394(squared);", "node->normal.x = dy * inverse;",
        "node->normal.y = dx * inverse;", "node->dist = node[-1].dist + length;",
        "if (count > 1) {"]
    j = i + "    "
    inner = ["f32 scale;", "f32 sumY;", "f32 sumX;", "f32 px = node[-1].normal.x;",
             "f32 py = node[-1].normal.y;", "", "sumY = py + node->normal.y;",
             "sumX = px + node->normal.x;", "scale = 1.0f / (px * sumX + py * sumY);",
             "node[-1].normal.x = sumX * scale;", "node[-1].normal.y = sumY * scale;"]
    s = "".join(head) + decl + "\n" + "".join(i + c + "\n" for c in code)
    s += "".join((j + c if c else "") + "\n" for c in inner)
    s += i + "} else {\n" + j + "node[-1].normal = node->normal;\n" + i + "}\n"
    return s


REPL = {}
for order in itertools.permutations(["dx", "dy", "length", "squared", "inverse"]):
    tag = "".join({"dx": "x", "dy": "y", "length": "l", "squared": "q", "inverse": "i"}[v] for v in order)
    REPL["flat_" + tag] = [(FLATCALL, body("            ", order))]
    REPL["stop_" + tag] = [(STOPCALL, body("        ", order))]

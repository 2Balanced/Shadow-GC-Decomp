"""Wave 59 (R3): fn_804754F4's flat line written out in the function (no inline expansion, so 12
fewer @N numbers), with every declaration order of the corner block's five locals."""
import itertools
SCORE = ["fn_804754F4"]
FLATCALL = "            SubPathLinetoFlat(sub, &p[3]);\n"
STOPCALL = "        SubPathLineto(sub, &p[3]);\n"
TAG = {"dx": "x", "dy": "y", "length": "l", "squared": "q", "inverse": "i",
       "scale": "s", "sumY": "Y", "sumX": "X", "px": "p", "py": "P"}


def body(ind, order, inner, init=True):
    i = ind
    j = i + "    "
    s = i + "s32 count = fn_8047E03C(sub->segments);\n"
    s += i + "Rt2dPathNode *node = (Rt2dPathNode *)fn_8047DDBC(sub->segments, 0x30190);\n"
    s += "".join(i + "f32 %s;\n" % v for v in order) + "\n"
    code = ["node->type = 1;", "node->pos.x = p[3].x;", "node->pos.y = p[3].y;",
            "dy = p[3].y - node[-1].pos.y;", "dx = node[-1].pos.x - p[3].x;",
            "squared = dy * dy + dx * dx;", "length = fn_80482340(squared);",
            "inverse = fn_80482394(squared);", "node->normal.x = dy * inverse;",
            "node->normal.y = dx * inverse;", "node->dist = node[-1].dist + length;",
            "if (count > 1) {"]
    s += "".join(i + c + "\n" for c in code)
    for v in inner:
        if init and v == "px":
            s += j + "f32 px = node[-1].normal.x;\n"
        elif init and v == "py":
            s += j + "f32 py = node[-1].normal.y;\n"
        else:
            s += j + "f32 %s;\n" % v
    s += "\n"
    if not init:
        s += j + "px = node[-1].normal.x;\n" + j + "py = node[-1].normal.y;\n"
    s += "".join(j + c + "\n" for c in ["sumY = py + node->normal.y;", "sumX = px + node->normal.x;",
                                         "scale = 1.0f / (px * sumX + py * sumY);",
                                         "node[-1].normal.x = sumX * scale;", "node[-1].normal.y = sumY * scale;"])
    s += i + "} else {\n" + j + "node[-1].normal = node->normal;\n" + i + "}\n"
    return s


REPL = {}
OUT = ["inverse", "length", "squared", "dy", "dx"]   # flat_ilqyx (F8 with the corner block as in the helper)
for inner in itertools.permutations(["scale", "sumY", "sumX", "px", "py"]):
    tag = "".join(TAG[v] for v in inner)
    REPL["fi_" + tag] = [(FLATCALL, body("            ", OUT, inner))]
    REPL["fn_" + tag] = [(FLATCALL, body("            ", OUT, inner, False))]

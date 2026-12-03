"""Wave 51 (R2): fn_804754F4 halving statement orders (with the x0-before-x1 load)."""
import itertools
OLD = """        f32 x1 = p[1].x;
        f32 bx;
        f32 by;
        f32 blen;
        f32 ax;
        f32 ay;
        f32 dot;
        f32 y0 = p[0].y;
        RwBool flat;
        f32 tolerance = lbl_805E1950.flatDepth;
        f32 y1 = p[1].y;
        f32 x0 = p[0].x;
"""
NEW = OLD.replace("f32 x1 = p[1].x;", "f32 x1;") + "        x1 = p[1].x;\n"
S = {
 "l1x": "            left[1].x = 0.5f * (x0 + x1);\n",
 "l1y": "            left[1].y = 0.5f * (y0 + y1);\n",
 "mx": "            mid.x = 0.5f * (x1 + p[2].x);\n",
 "my": "            mid.y = 0.5f * (y1 + p[2].y);\n",
 "r2x": "            right[2].x = 0.5f * (p[3].x + p[2].x);\n",
 "r2y": "            right[2].y = 0.5f * (p[3].y + p[2].y);\n",
 "l2y": "            left[2].y = 0.5f * (left[1].y + mid.y);\n",
 "l2x": "            left[2].x = 0.5f * (left[1].x + mid.x);\n",
 "r1x": "            right[1].x = 0.5f * (right[2].x + mid.x);\n",
 "r1y": "            right[1].y = 0.5f * (right[2].y + mid.y);\n",
 "l3x": "            left[3].x = 0.5f * (left[2].x + right[1].x);\n",
 "l3y": "            left[3].y = 0.5f * (left[2].y + right[1].y);\n",
}
CUR = ["l1x", "l1y", "mx", "my", "r2x", "r2y", "l2y", "l2x", "r1x", "r1y", "l3x", "l3y"]
OLDH = "".join(S[k] for k in CUR)
orders = {
 "cur": CUR,
 "pairs": ["l1x", "l1y", "mx", "my", "r2x", "r2y", "l2x", "l2y", "r1x", "r1y", "l3x", "l3y"],
 "xfirst": ["l1x", "mx", "r2x", "l2x", "r1x", "l3x", "l1y", "my", "r2y", "l2y", "r1y", "l3y"],
 "x3y3": ["l1x", "mx", "r2x", "l1y", "my", "r2y", "l2x", "r1x", "l2y", "r1y", "l3x", "l3y"],
 "x3y3b": ["l1x", "mx", "r2x", "l1y", "my", "r2y", "l2x", "l2y", "r1x", "r1y", "l3x", "l3y"],
 "x3y3c": ["l1x", "mx", "r2x", "l1y", "my", "r2y", "l2x", "r1x", "l3x", "l2y", "r1y", "l3y"],
 "x3y3d": ["l1x", "mx", "r2x", "l1y", "my", "r2y", "l2y", "l2x", "r1x", "r1y", "l3x", "l3y"],
}
REPL = {k: [(OLD, NEW), (OLDH, "".join(S[x] for x in o))] for k, o in orders.items()}
SCORE = ["fn_804754F4"]

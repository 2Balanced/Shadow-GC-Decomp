"""Wave 51 (R2): fn_804754F4 halving with copies (an allocator-deleted copy reschedules the block)."""
OLD = """            RwV2d mid;

            left[1].x = 0.5f * (x0 + x1);
            mid.x = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + p[2].y);
"""
V = {
 "mxy": """            f32 midx;
            f32 midy;

            left[1].x = 0.5f * (x0 + x1);
            midx = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            midy = 0.5f * (y1 + p[2].y);
#define mid_x midx
""",
 "tcopy": """            RwV2d mid;
            f32 t;

            t = x0;
            left[1].x = 0.5f * (t + x1);
            mid.x = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + p[2].y);
""",
 "half": """            RwV2d mid;
            f32 half = 0.5f;

            left[1].x = half * (x0 + x1);
            mid.x = half * (x1 + p[2].x);
            left[1].y = half * (y0 + y1);
            mid.y = half * (y1 + p[2].y);
""",
 "p2": """            RwV2d mid;
            f32 x2 = p[2].x;
            f32 y2 = p[2].y;

            left[1].x = 0.5f * (x0 + x1);
            mid.x = 0.5f * (x1 + x2);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + y2);
""",
}
REPL = {k: [(OLD, v)] for k, v in V.items()}
REPL["mxy"] = [(OLD, V["mxy"].replace("#define mid_x midx\n", ""))] + [(a, b) for a, b in [
    ("left[2].y = 0.5f * (left[1].y + mid.y);", "left[2].y = 0.5f * (left[1].y + midy);"),
    ("left[2].x = 0.5f * (left[1].x + mid.x);", "left[2].x = 0.5f * (left[1].x + midx);"),
    ("right[1].x = 0.5f * (right[2].x + mid.x);", "right[1].x = 0.5f * (right[2].x + midx);"),
    ("right[1].y = 0.5f * (right[2].y + mid.y);", "right[1].y = 0.5f * (right[2].y + midy);")]]
REPL["half_all"] = REPL["half"] + [("0.5f * (", "half * (")] * 8
SCORE = ["fn_804754F4"]

"""Wave 59 (R3): fn_804754F4's halving on the regH0 base of W59R3e (axay_r1x_l3x_sw_Dy0_end): the
order of the right[1] sums and products, which the pass-0 schedule ties on source order."""
SCORE = ["fn_804754F4"]
OLD = """            left[1].x = 0.5f * (x0 + x1);
            mid.x = 0.5f * (x1 + p[2].x);
            left[1].y = 0.5f * (y0 + y1);
            mid.y = 0.5f * (y1 + p[2].y);
            right[2].x = 0.5f * (p[3].x + p[2].x);
            right[2].y = 0.5f * (p[3].y + p[2].y);
            left[2].y = 0.5f * (left[1].y + mid.y);
            left[2].x = 0.5f * (left[1].x + mid.x);
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * (right[2].y + mid.y);
            left[3].x = 0.5f * (left[2].x + right[1].x);
            left[3].y = 0.5f * (left[2].y + right[1].y);
"""
HEAD = """            ax = x0 + x1;
            left[1].x = 0.5f * ax;
            ax = x1 + p[2].x;
            mid.x = 0.5f * ax;
            ay = y0 + y1;
            left[1].y = 0.5f * ay;
            ay = y1 + p[2].y;
            mid.y = 0.5f * ay;
            ax = p[3].x + p[2].x;
            right[2].x = 0.5f * ax;
            ay = p[3].y + p[2].y;
            right[2].y = 0.5f * ay;
            ax = left[1].x + mid.x;
            left[2].x = 0.5f * ax;
            ay = left[1].y + mid.y;
            left[2].y = 0.5f * ay;
"""
TAIL = {
    "base": """            right[1].x = 0.5f * (right[2].x + mid.x);
            ay = right[2].y + mid.y;
            right[1].y = 0.5f * ay;
            left[3].x = 0.5f * (left[2].x + right[1].x);
            ay = left[2].y + right[1].y;
            left[3].y = 0.5f * ay;
""",
    "r1y_first": """            ay = right[2].y + mid.y;
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * ay;
            left[3].x = 0.5f * (left[2].x + right[1].x);
            ay = left[2].y + right[1].y;
            left[3].y = 0.5f * ay;
""",
    "r1y_first_l3": """            ay = right[2].y + mid.y;
            right[1].x = 0.5f * (right[2].x + mid.x);
            right[1].y = 0.5f * ay;
            ay = left[2].y + right[1].y;
            left[3].x = 0.5f * (left[2].x + right[1].x);
            left[3].y = 0.5f * ay;
""",
    "r1y_first_ax": """            ay = right[2].y + mid.y;
            ax = right[2].x + mid.x;
            right[1].x = 0.5f * ax;
            right[1].y = 0.5f * ay;
            left[3].x = 0.5f * (left[2].x + right[1].x);
            ay = left[2].y + right[1].y;
            left[3].y = 0.5f * ay;
""",
}
FN = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
END = "            fn_804754F4(sub, right, depth);\n        }\n    }\n}\n"
CALL2 = "            fn_804754F4(sub, right, depth);\n"
REPL = {}
for name, tail in TAIL.items():
    REPL[name] = [(OLD, HEAD + tail), (FN, "#pragma opt_dead_assignments off\n" + FN),
                  (END, END + "#pragma opt_dead_assignments reset\n"),
                  (CALL2, CALL2 + "            ay = 0.0f;\n")]
# Without the dead assignment (and its pragma).
REPL["r1y_first_nodead"] = [(OLD, HEAD + TAIL["r1y_first"])]
REPL["r1y_first_l3_nodead"] = [(OLD, HEAD + TAIL["r1y_first_l3"])]
# The dead assignment's pragma only (no dead assignment).
REPL["r1y_first_pragma"] = REPL["r1y_first"][:3]

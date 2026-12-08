"""Wave 58 (R3): fn_804754F4's halving through inline helpers (a coalesced return copy would make
the allocator delete an instruction in the block, which reschedules it after allocation)."""
SCORE = ["fn_804754F4"]
ANCH = "void fn_804754F4(Rt2dPath *sub, const RwV2d *p, s32 depth) {"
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
import re
def half(s):
    return re.sub(r"0\.5f \* \(([^+]+) \+ ([^)]+)\)", r"Half(\1, \2)", s)
H = "static inline f32 Half(f32 a, f32 b) { return 0.5f * (a + b); }\n\n"
H2 = "static inline f32 Half(f32 a, f32 b) {\n    f32 h = 0.5f * (a + b);\n\n    return h;\n}\n\n"
REPL = {
    "half": [(ANCH, H + ANCH), (OLD, half(OLD))],
    "half_local": [(ANCH, H2 + ANCH), (OLD, half(OLD))],
    "lptr": [(OLD, "            RwV2d *l = left;\n\n" + OLD.replace("left[", "l[")), ("fn_804754F4(sub, left, depth);", "fn_804754F4(sub, l, depth);")],
    "lptr_call": [("fn_804754F4(sub, left, depth);", "{\n                RwV2d *l = left;\n\n                fn_804754F4(sub, l, depth);\n            }")],
}

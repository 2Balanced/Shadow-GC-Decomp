"""Wave 58 (R3): fn_804754F4's halving: sums as variables (later webs / declared locals), scored
by the halving block's float registers against retail's (build/t/fscore.py)."""
SCORE = ["fn_804754F4"]
OLD = """            RwV2d mid;

            left[1].x = 0.5f * (x0 + x1);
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
lines = [l for l in OLD.splitlines() if " = 0.5f * (" in l]
def via(var, decl=True):
    out = ["            RwV2d mid;\n"] + (["            f32 %s;\n" % var] if decl else []) + ["\n"]
    for l in lines:
        m = re.match(r"(\s*)(\S+) = 0\.5f \* \((.+)\);", l)
        out.append("%s%s = %s;\n%s%s = 0.5f * %s;\n" % (m.group(1), var, m.group(3), m.group(1), m.group(2), var))
    return "".join(out)
def via2(vx, vy):
    out = ["            RwV2d mid;\n", "\n"]
    for l in lines:
        m = re.match(r"(\s*)(\S+) = 0\.5f \* \((.+)\);", l)
        v = vx if m.group(2).endswith(".x") else vy
        out.append("%s%s = %s;\n%s%s = 0.5f * %s;\n" % (m.group(1), v, m.group(3), m.group(1), m.group(2), v))
    return "".join(out)
REPL = {
    "t_local": [(OLD, via("t"))],
    "t_dot": [(OLD, via("dot", False))],
    "t_blen": [(OLD, via("blen", False))],
    "t_axay": [(OLD, via2("ax", "ay"))],
    "t_bxby": [(OLD, via2("bx", "by"))],
    "t_x0y0": [(OLD, via2("x0", "y0"))],
}
